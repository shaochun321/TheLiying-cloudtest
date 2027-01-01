"""Warm F2 archive adapter. No launch, network or old batch writes at import."""
import hashlib, json, os, re, shutil, signal, struct, sys, threading, time
from pathlib import Path
import numpy as np
import zstandard as zstd

if not __debug__:
    raise RuntimeError("archive checks require assertions")
CODE = Path(__file__).resolve().parent
from plan import CASES, END, LIMIT
BASE=CODE.parent
REPO=BASE.parents[1]
ROOT=REPO.parent
OUT=ROOT/'output'
HERE=OUT/'F2_WARM_LOCAL_R1_STAGE'
CASE=os.environ.get('F2_CASE',CASES[0])
if CASE not in CASES:
    raise ValueError('bad case selection')
SOURCE=BASE/'deck'
sys.path.insert(0,str(REPO))
import header_gate
from replay_cache import VerifiedReplay
import op_check as gate
import numeric_review
import ctypes
from tools.archive193 import decode_col, digest, encode, punch
from inherited import unpack, resources, logs

budget=json.loads((SOURCE/"BUDGET.json").read_bytes())
NV, ROWS, STRIDE = (budget[k] for k in ("columns","rows","stride"))
MiB = 1 << 20


def require(condition, label):
    if not condition:
        raise ValueError(label)

def syncdir(d):
    fd = os.open(d, os.O_DIRECTORY|os.O_RDONLY)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)

def save_new(p, data):
    if not isinstance(data, bytes):
        data = json.dumps(data, ensure_ascii=False, separators=(',',':')).encode()+b'\n'
    tmp = p.with_name(p.name+'.writing')
    with tmp.open('xb') as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())
    # No replacing an existing commit on a second invocation.
    os.link(tmp,p)
    syncdir(p.parent)
    tmp.unlink()
    syncdir(p.parent)

def read(p):
    return json.loads(p.read_bytes())

def lines(p):
    if not p.exists():
        return []
    b = p.read_bytes()
    require(not b or b.endswith(b'\n'), 'uncommitted journal tail')
    return [json.loads(x) for x in b.splitlines()]

def journal(p, **fields):
    row=dict(t=time.time(), **fields)
    with p.open('a') as f:
        f.write(json.dumps(row, separators=(',',':'))+'\n')
        f.flush()
        os.fsync(f.fileno())
    syncdir(p.parent)
    return row

def inspect_header(raw, job, final=False):
    parsed = header_gate.ready(raw,NV,finished=final)
    if parsed is None:
        return None
    h, nv, points, names = parsed
    cols,n = gate.parse(h.removesuffix(b'Binary:\n'))
    require(n == points and dict(cols)==gate.spec(job) and
            [x[0] for x in cols]==names and len(set(names))==NV and
            cols[0]==('time','time'), 'column name/type/order')
    return h,cols,n

def matrix(data, last=None):
    require(0 < len(data) <= ROWS*STRIDE and len(data)%STRIDE==0,'row extent')
    a = np.frombuffer(data,dtype='<f8').reshape(-1,NV)
    require(np.isfinite(a).all() and (np.diff(a[:,0])>0).all(), 'row integrity')
    if last is not None:
        require(a[0,0]>last,'block time regression')
    return a

_bound=ctypes.CDLL("libzstd.so.1").ZSTD_compressBound
_bound.argtypes=[ctypes.c_size_t]
_bound.restype=ctypes.c_size_t

def bound(rows,index_size):
    maximum=4+index_size+NV*_bound(8*rows)
    require(0<rows<=ROWS and 0<index_size<=32768 and maximum<=LIMIT,'object budget')
    return maximum

def pack(data, first, pos):
    a=matrix(data)
    z=zstd.ZstdCompressor(level=3)
    frames=[]; cols=[]
    for col in encode(data,NV):
        b=z.compress(col.tobytes())
        cols.append([pos,len(b)])
        pos+=len(b)
        frames.append(b)
    h=digest(data)
    record=dict(first_row=first,rows=len(a),raw_payload_sha256=h,columns=cols,roundtrip_sha256=h)
    index=json.dumps(record,separators=(',',':')).encode()
    obj=struct.pack('<I',len(index))+index+b''.join(frames)
    require(len(obj)<=bound(len(a),len(index)),'COS object too large')
    return obj,record,pos

def decode(obj, rec):
    frames=unpack(obj,rec)
    require(0<rec['rows']<=ROWS and len(rec['columns'])==NV,'block geometry')
    base=rec['columns'][0][0]
    pos=0
    a=np.empty((rec['rows'],NV),dtype='<f8')
    for j,(at,n) in enumerate(rec['columns']):
        require(at==base+pos and n>0 and pos+n<=len(frames),'frame extent')
        a[:,j]=decode_col(frames[pos:pos+n],len(a))
        pos+=n
    data=a.tobytes()
    require(pos==len(frames) and digest(data)==rec['raw_payload_sha256']==rec['roundtrip_sha256'],'payload hash')
    matrix(data)
    return data,frames

def meta(obj):
    return dict(bytes=len(obj),sha256=digest(obj))

class Outbox:
    """One writer, one ordered sender. A block enters the queue only after index sync."""
    def __init__(self, path, identity, quota, reopen=False):
        self.path=path.resolve()
        self.quota=quota
        require(self.path.is_relative_to(HERE) and 0<quota<=256*MiB,'isolated spool')
        if not reopen:
            self.path.mkdir()
            syncdir(self.path.parent)
            save_new(self.path/'binding.json',identity)
        require(read(self.path/'binding.json')==identity,'wrong run')
        self.identity=identity
        self.slots=identity["slots"]
        self.lock=threading.Condition()
        self.cache=VerifiedReplay(identity)
        self.records=lines(self.path/'commits.jsonl')
        self.receipts=lines(self.path/'receipts.jsonl')
        self.cache.ack=len(self.receipts)
        for receipt in self.receipts:
            self.cache.note("first_verified",receipt["record"]["object"]["bytes"])
        self.closed=False
        self.failure=None
        self.thread=None
        require(len(self.receipts)<=len(self.records),'extra receipts')
        expected=set()
        for i,r in enumerate(self.records):
            require(r['slot']==i,'noncontiguous journal')
            if i<len(self.receipts):
                require(self.receipts[i]['record']==r and self.receipts[i]['verified'] is True,'receipt mismatch')
            else:
                expected.add(self.file(i))
                self.load(i)
        require(expected==set(self.path.glob('block-*.bin')) and not list(self.path.glob('*.writing')),
                'review interrupted local transaction')

    def file(self,i):
        return self.path/f'block-{i:06}.bin'

    def load(self,i):
        b=self.file(i).read_bytes()
        r=self.records[i]
        require(meta(b)==r['object'],'pending identity')
        return b

    def used(self):
        with self.lock:
            return sum(self.file(i).stat().st_blocks*512 for i in range(len(self.receipts),len(self.records)))

    def commit(self,obj,record):
        i=len(self.records)
        require(not self.closed and i<self.slots,'unavailable slot')
        require(self.used()+len(obj)+4096<=self.quota and
                shutil.disk_usage(self.path).free>max(576,self.identity['reserve_MiB'])*MiB+len(obj)+MiB,
                'spool reserve')
        if self.records:
            prev=self.records[-1]
            require(record['first_row']==prev['first_row']+prev['rows'],'row gap')
        p=self.file(i)
        save_new(p,obj)
        stored=p.read_bytes()
        require(stored==obj,'commit readback')
        decode(stored,record)
        fields=dict(slot=i,first_row=record['first_row'],rows=record['rows'],
                    raw_sha256=record['raw_payload_sha256'],object=meta(obj))
        with self.lock:
            self.records.append(journal(self.path/'commits.jsonl',**fields))
            self.lock.notify_all()

    def send(self,link):
        require(link.binding==self.identity,'remote binding')
        def work():
            try:
                while True:
                    with self.lock:
                        self.lock.wait_for(lambda:self.closed or len(self.records)>len(self.receipts))
                        i=len(self.receipts)
                        if i==len(self.records):
                            return
                        record=self.records[i]
                    payload=self.load(i)
                    key,verified=link.put_verified(i,payload)
                    require(verified==payload and meta(verified)==record['object'],'COS readback')
                    with self.lock:
                        journal(self.path/'receipts.jsonl',record=record,verified=True,key=key)
                        self.receipts.append(dict(record=record,verified=True,key=key))
                        self.file(i).unlink()
                        syncdir(self.path)
                        self.lock.notify_all()
                    self.cache.remember(i,key,record["object"],verified)
            except Exception as e:
                with self.lock:
                    self.failure=type(e).__name__
                    self.lock.notify_all()
                journal(self.path/'holds.jsonl',state='REMOTE_PENDING',slot=len(self.receipts),error=self.failure)
        with self.lock:
            require(not self.thread or not self.thread.is_alive(),'sender already running')
            self.failure=None
            self.thread=threading.Thread(target=work,daemon=True)
            self.thread.start()

    def seal(self):
        with self.lock:
            self.closed=True
            self.lock.notify_all()
        if self.thread:
            self.thread.join()
        return self.drained()

    def drained(self):
        return (self.closed and self.thread is not None and not self.thread.is_alive() and
                self.failure is None and len(self.records)>0 and len(self.records)==len(self.receipts)
                and not self.used() and not list(self.path.glob('block-*.bin')))

class CaptureF2:
    """Attach only to a newly staged runtime. No solver launch API."""
    def __init__(self,job,raw,spool):
        self.job,self.raw,self.spool=job,raw,spool
        self.path=spool.path
        require(raw.resolve().parent.parent==Path('/tmp') and raw.stat().st_dev==os.stat('/tmp').st_dev and job.resolve().is_relative_to(HERE) and raw.is_symlink() and
                raw.resolve().parent.name.startswith('bridge-f2-') and
                raw.resolve().is_relative_to(Path('/tmp')) and raw.stat().st_nlink==1 and
                raw.name=='accepted.raw' and raw.parent==job and not spool.records,'not a fresh run')
        self.inode=(raw.stat().st_dev,raw.stat().st_ino)
        require(spool.quota>=8*MiB and spool.identity.get("slots",0)>0,"no full block capacity")
        self.initial=None
        self.done=self.pos=0
        self.last=None
        self.complete=False
        self.payload=hashlib.sha256()
        self.warm_samples=0
        self.warm_failures=set()
        self.warm_checked=False

    def poll(self,final=False):
        require(not self.complete,'already finalized')
        if self.initial is None and not final and self.raw.stat().st_size==0:
            return
        if self.initial is None:
            v=inspect_header(self.raw,self.job,final)
            if v is None or self.raw.stat().st_size<len(v[0])+STRIDE:
                require(not final,'missing first row')
                return
            h,cols,_=v
            with self.raw.open('rb') as f:
                f.seek(len(h))
                first=gate.first(self.job,h.removesuffix(b'Binary:\n'),f.read(STRIDE))
            save_new(self.path/'FIRST.json',first)
            save_new(self.path/'INITIAL_HEADER.bin',h)
            save_new(self.path/'FORMAT.json',dict(version=1,names=[k for k,_ in cols],variables=NV,
                     payload_offset=len(h),block_rows=ROWS,runtime_is_sparse_NOT_original_RAW=True))
            self.initial=h
            self.columns=cols
        if final:
            h,cols,n=inspect_header(self.raw,self.job,True)
            clean=lambda x:re.sub(rb'No. Points: *\d+ *',b'',x)
            require(len(h)==len(self.initial) and clean(h)==clean(self.initial),'header drift')
            final_header=self.path/'FINAL_HEADER.bin'
            if not final_header.exists():
                save_new(final_header,h)
            require(final_header.read_bytes()==h,'changed terminal header')
        with self.raw.open('r+b',buffering=0) as f:
            s=os.fstat(f.fileno())
            require((s.st_dev,s.st_ino)==self.inode,'RAW replaced')
            available=(s.st_size-len(self.initial))//STRIDE
            safe=available if final else max(0,available-2*ROWS)
            while safe-self.done>=ROWS or (final and safe>self.done):
                if not self.room() or self.spool.failure:
                    return 'HOLD'
                nrows=min(ROWS,safe-self.done)
                start=len(self.initial)+self.done*STRIDE
                data=os.pread(f.fileno(),nrows*STRIDE,start)
                require(len(data)==nrows*STRIDE,'short RAW read')
                a=matrix(data,self.last)
                require(self.done or a[0,0]==0,'time origin')
                if not self.warm_checked:
                    count,bad=gate.powered(dict(zip((k for k,_ in self.columns),a.T)))
                    self.warm_samples+=count
                    self.warm_failures.update(bad)
                    if a[-1,0]>=10.:
                        self.warm_checked=True
                        save_new(self.path/'WARM_READY.json',dict(samples=self.warm_samples,
                            failed=sorted(self.warm_failures),through_block_end_s=float(a[-1,0])))
                        require(self.warm_samples and not self.warm_failures,'powered readiness review')
                obj,r,end=pack(data,self.done,self.pos)
                self.spool.commit(obj,r)
                # Index lives inside the signed object. Retain the compact extent locally.
                self.payload.update(data)
                punch(f.fileno(),start,start+len(data))
                self.done+=nrows
                self.pos=end
                self.last=float(a[-1,0])
                # Return to resource supervision after each online commit.
                if not final: break
        if final:
            require(self.warm_checked and self.done==n and abs(self.last-END)<=1e-10,'unfinished transient')
            save_new(self.path/'CAPTURE.json',dict(rows=self.done,payload_sha256=self.payload.hexdigest(),header=meta(h)))
            self.complete=True
            return 'COMPLETE'

    def room(self):
        return (len(self.spool.records)<self.spool.slots and
                self.spool.used()+8*MiB<=self.spool.quota and
                shutil.disk_usage(self.path).free>max(608,self.spool.identity['reserve_MiB']+32)*MiB)

    def blocks(self,link,first_pass=True,windows=None):
        require(windows is None,'F2 requires full replay')
        require(self.complete and self.spool.drained() and link.binding==self.spool.identity,'reader interlock')
        require(read(self.path/'CLOSED.json')['rows']==self.done,'solver closure')
        header=(self.path/'FINAL_HEADER.bin').read_bytes()
        cols,n=gate.parse(header.removesuffix(b'Binary:\n'))
        require(n==self.done and dict(cols)==gate.spec(self.job) and
                [k for k,_ in cols]==read(self.path/'FORMAT.json')['names'],'final header identity')
        capture=read(self.path/'CAPTURE.json')
        require(capture['header']==meta(header) and capture['rows']==n,'header drift')
        full=hashlib.sha256(header)
        payload=hashlib.sha256()
        first=pos=0
        last=None
        if first_pass:
            self.extents=[]
            order=self.job/'accepted_order.bin'
            require(order.stat().st_size==17*(n-1),'accepted order excludes only t=0')
            dtype=np.dtype([('t','<f8'),('step','<f8'),('order','u1')])
        else:
            require(len(self.extents)==len(self.spool.records) and (self.path/'REBUILT.json').exists(),'pass order')
        for i,receipt in enumerate(self.spool.receipts):
            record=receipt['record']
            require(receipt['verified'] and record==self.spool.records[i] and record['slot']==i,'receipt mismatch')
            b=self.spool.cache.fetch(link,i,receipt['key'],record['object'],first_pass,meta)
            require(meta(b)==record['object'],'object hash')
            size=struct.unpack('<I',b[:4])[0]
            require(0<size<=32768,'index extent')
            r=json.loads(b[4:4+size])
            require(record['raw_sha256']==r['raw_payload_sha256'] and
                    record['first_row']==r['first_row'] and record['rows']==r['rows'],'receipt index')
            data,frames=decode(b,r)
            a=matrix(data,last)
            last=float(a[-1,0])
            if first_pass:
                require(r['first_row']==first and (first or a[0,0]==0) and r['columns'][0][0]==pos,'rebuild order')
                # The fixed backend calls tg3193_accept only on actual integration steps.
                with order.open('rb') as f:
                    f.seek(17*max(0,first-1))
                    expected=a[int(first==0):,0]
                    steps=np.fromfile(f,dtype=dtype,count=len(expected))
                    require(np.array_equal(steps['t'],expected),'accepted order time mismatch')
                    require(np.isfinite(steps['step']).all() and (steps['step']>0).all() and
                            np.isin(steps['order'],[1,2]).all(),'invalid accepted step/order')
                self.extents.append((float(a[0,0]),last))
                first+=len(a)
                pos+=len(frames)
                full.update(data)
                payload.update(data)
            yield {name:a[:,j] for j,(name,_) in enumerate(cols)}
        if first_pass:
            require(first==self.done and last==self.last and capture['payload_sha256']==payload.hexdigest(),'capture vs GET')
            save_new(self.path/'REBUILT.json',dict(rows=first,columns=NV,endpoint=last,
                reconstructed_raw_sha256=full.hexdigest(),payload_sha256=payload.hexdigest(),
                accepted_order_rows=n-1,accepted_order_time_verified=True,
                final_header_sha256=digest(header),header_count_consistent=True,final_archive_roundtrip_verified=True,
                remote_verified_on_upload=True,
                fresh_remote_rebuild_all=not self.spool.cache.hits['rebuild']))

class Watch:
    """No process creation or termination. Only resume a child this object stopped."""
    def __init__(self, proc, capture):
        self.proc=proc
        self.capture=capture
        self.paused=False
        self.last=0
        self.pid=proc.pid
        self.proc_dir=Path('/proc')/str(self.pid)
        self.birth=self.start_tick()

    def start_tick(self):
        return int((self.proc_dir/'stat').read_text().rsplit(')',1)[1].split()[19])

    def step(self):
        cap=self.capture
        cap.spool.cache.pressure()
        mb=resources(cap.path)
        size=cap.raw.stat().st_blocks*512
        reserve=max(576,cap.spool.identity['reserve_MiB'])
        exhausted=mb['ram']<2048*MiB or mb['tmp']<640*MiB
        sender_lost=not cap.spool.thread or not cap.spool.thread.is_alive()
        pending=sender_lost or bool(cap.spool.failure)
        stop=pending or not cap.room() or exhausted or size>350*MiB
        low=(not stop and size<192*MiB and mb['free']>(reserve+48)*MiB
             and cap.spool.used()<=cap.spool.quota//4)
        if os.waitid(os.P_PID,self.pid,os.WEXITED|os.WNOHANG|os.WNOWAIT) is not None:
            return 'EXITED'
        require(self.start_tick()==self.birth,'process identity')
        action='observe'
        if stop and not self.paused:
            os.kill(self.pid,signal.SIGSTOP)
            self.paused=True
            action='SIGSTOP'
        elif self.paused and low:
            os.kill(self.pid,signal.SIGCONT)
            self.paused=False
            action='SIGCONT'
        if action!='observe' or time.monotonic()-self.last>=5:
            status=(self.proc_dir/'status').read_text()
            peaks=dict(re.findall(r'^(VmRSS|VmHWM):\s+(\d+)',status,re.M))
            journal(cap.path/'monitor.jsonl',pid=self.pid,birth=self.birth,action=action,
                    pending=cap.spool.used(),allocated=size,KiB=peaks,**mb)
            self.last=time.monotonic()
        if pending:
            return 'REMOTE_PENDING'
        if self.paused and len(cap.spool.records)>=cap.spool.slots:
            return 'KEYS_EXHAUSTED'
        # Continue committing already written rows while stopped for RAW pressure.
        if cap.room() and mb['ram']>512*MiB:
            # Compression and punching are what free tmpfs during a pressure hold.
            try:
                cap.poll()
            except Exception:
                if not self.paused and os.waitid(os.P_PID,self.pid,os.WEXITED|os.WNOHANG|os.WNOWAIT) is None:
                    os.kill(self.pid,signal.SIGSTOP)
                    self.paused=True
                raise
        return 'HELD' if self.paused else 'RUNNING'

    def finish(self):
        cap=self.capture
        cap.spool.cache.pressure()
        if self.proc.returncode is None:
            got,status,ru=os.wait4(self.pid,os.WNOHANG)
            require(got==self.pid,'still running')
            self.proc.returncode=os.waitstatus_to_exitcode(status)
            save_new(cap.path/'EXIT.json',dict(pid=got,code=self.proc.returncode,ru_maxrss_KiB=ru.ru_maxrss))
        text=(cap.job/'solver.log').read_text(errors='replace')
        marks=['TG3_READY_OP_ATTEMPTED','TG3_OP_VERIFIED','TG3_READY_TRANSIENT_STARTED']
        require(self.proc.returncode==0 and not logs(text)['fatal'] and
                all(text.count(x)==1 for x in marks) and
                [text.index(x) for x in marks]==sorted(text.index(x) for x in marks),'solver completion')
        if not cap.complete and cap.poll(final=True)=='HOLD':
            return 'REMOTE_PENDING' if cap.spool.failure else 'DRAIN_REQUIRED'
        require(list(map(int,re.findall(r'No\. of Data Rows\s*:\s*(\d+)',text)))==[1,cap.done]
                and re.findall(r'Accepted timepoints\s*=\s*(\d+)',text)==[str(cap.done)],'log counts')
        if not cap.spool.seal():
            return 'REMOTE_PENDING'
        save_new(cap.path/'CLOSED.json',dict(rows=cap.done,end=cap.last,pid=self.pid))
        return 'REBUILD_REQUIRED'
