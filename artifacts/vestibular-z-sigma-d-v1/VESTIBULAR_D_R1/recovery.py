"""Network backpressure for the frozen Stage D transport. Does not launch solvers."""
import os,sys,time,json,re,signal,urllib.request,urllib.error,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parent
OLD=ROOT.parent/'VESTIBULAR_D'
sys.path.insert(0,str(OLD))
import series as base
from stream import vc,cos,old,journal,save,read,sha,digest
WAIT=(300,600,900)
RECOVER={401,403,408,425,429,500,502,503,504,None}
PREFIX='gpt/thermal-g3/v6/2026-12-14/vestibular-d/z-sigma-v1/'
class Watch(base.Watch):
    held=False
    def hold(self):
        if self.held:return
        if self.proc and self.proc.poll() is None:
            self.proc.send_signal(signal.SIGSTOP)
            self.paused=True
            self.held=True
            journal(self.j/'pressure.jsonl',action='network_pause',pid=self.proc.pid)
    def __call__(self,p):
        if not self.held:return super().__call__(p)
        r=old.resources(p)
        if r['free']<2**29 or r['ram']<2**31:raise OSError('reserve unsafe')
        if time.monotonic()-self.last>=30:
            journal(self.j/'resources.jsonl',network_pause=True,**r)
            self.last=time.monotonic()
        return r
    def release(self):
        if self.held:
            self.held=False
            self.last=0
            self(self.j.parent) # pressure hysteresis still applies
            journal(self.j/'pressure.jsonl',action='network_verified',pid=self.proc.pid,pressure_hold=self.paused)

class Link(vc.VerifiedCOS):
    def __init__(self,parent,signed,watch):
        super().__init__(parent,signed,watch,self.request)
        self.watch=watch
    def request(self,method,url,data,timeout):
        req=urllib.request.Request(url,data=data,method=method,headers={'x-cos-forbid-overwrite':'true'} if method=='PUT' else {})
        try:
            with urllib.request.build_opener(vc.NoRedirect).open(req,timeout=timeout) as f:
                b=f.read(vc.LIMIT+1)
                if f.length and len(b)<=vc.LIMIT:raise vc.http.client.IncompleteRead(b,f.length)
                return f.status,b
        except urllib.error.HTTPError as e:
            with e:
                b=e.read(16384)
                code=re.search(rb'<Code>([A-Za-z0-9._-]{1,80})</Code>',b)
                self.log(method=method,status=e.code,object=req.selector.partition('?')[0],
                         cos_code=code[1].decode() if code else None,
                         headers={k:e.headers.get(k) for k in ('Date','Server','x-cos-request-id','Content-Type','Retry-After')},
                         error_body_prefix_sha256=digest(b))
                return e.code,b
    def wait(self,key,n,reason,write):
        self.watch.hold()
        delay=WAIT[min(n-1,len(WAIT)-1)]
        _,expiry=self.link(key,'GET')
        if write:expiry=min(expiry,self.link(key,'PUT')[1])
        delay=min(delay,max(0,expiry-time.time()-2))
        if delay<1:raise vc.TransportStop('signature validity exhausted')
        self.log(key=key,cycle=n,reason=reason,wait_seconds=delay,expires=expiry)
        end=time.monotonic()+delay
        while time.monotonic()<end:
            self.watch(self.path)
            time.sleep(max(0,min(10,end-time.monotonic())))
    def transfer(self,rec,data=None,check_first=False):
        key=rec['key']
        can_write=data is not None
        put=can_write and not check_first
        last_put=-1
        cycle=0
        while True:
            if put:
                last_put=cycle
                status,_=self.attempt('PUT',key,cycle+1,time.monotonic()+120,data)
                if status not in RECOVER|{200,409}:raise vc.TransportStop('PUT refused '+str(status))
                put=False
                if status in RECOVER:self.watch.hold()
            status,b=self.attempt('GET',key,cycle+1,time.monotonic()+120)
            if status==200:
                ok=len(b)==rec['bytes'] and digest(b)==rec['sha256'] and (not can_write or b==data)
                self.log(key=key,verified=ok,bytes=len(b),sha256=digest(b))
                if not ok:raise vc.TransportStop('remote content mismatch')
                self.watch.release()
                return b
            if status==404 and can_write and re.search(rb'<Code>NoSuchKey</Code>',b):
                if last_put!=cycle:
                    put=True
                    continue
            elif status not in RECOVER|{404}:raise vc.TransportStop('GET refused '+str(status))
            cycle+=1
            self.wait(key,cycle,'GET '+str(status),can_write)
    def verify(self,rec):
        return self.transfer(rec)
    def put(self,name,data):
        if not 0<len(data)<=vc.LIMIT:raise vc.TransportStop('size')
        key=vc.CANDIDATE+name
        self.link(key,'GET')
        self.link(key,'PUT')
        path=self.pending/name
        with path.open('xb') as f:
            f.write(data)
            f.flush()
            os.fsync(f.fileno())
        fd=os.open(self.pending,os.O_DIRECTORY)
        try:os.fsync(fd)
        finally:os.close(fd)
        rec=dict(key=key,bytes=len(data),sha256=digest(data))
        self.log(pending=True,**rec)
        self.transfer(rec,data)
        path.unlink()
        return rec

def salvage(signed):
    failed=OLD/'02_minus_xy'
    assert sha(signed)==read(failed/'COVERAGE.json')['signed_sha']
    vc.CANDIDATE=PREFIX+'02_minus_xy/'
    name='block-000285.bin'
    data=(failed/'pending'/name).read_bytes()
    rec=dict(key=vc.CANDIDATE+name,bytes=len(data),sha256=digest(data))
    assert rec['sha256']=='489edf27ff94256cff2feea252cb6cc57c6fcbb7097372f62fe507dbb633679b'
    parent=ROOT/'salvage'
    parent.mkdir()
    client=Link(parent,signed,Watch(parent))
    client.transfer(rec,data,check_first=True)
    save(parent/'RECEIPT.json',dict(**rec,verified=True,partial_only=True))
    print('SALVAGED',rec,flush=True)
if __name__=='__main__':salvage(Path(sys.argv[1]))
