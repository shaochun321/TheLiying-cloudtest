"""Warm F2 production wrapper. No network or process creation during check."""
import argparse, fcntl, json, os, signal, subprocess, sys, tarfile, tempfile, time
from pathlib import Path
from bridge import (CODE,HERE,ROOT,REPO,OUT,SOURCE,MiB,LIMIT,NV,ROWS,BASE,CASES,CASE,
                    Watch,CaptureF2,Outbox,require,gate,read,lines,journal,
                    digest,meta,save_new,syncdir,resources,logs)
from plan import FIRST, END, EXPERIMENT
from channel import Channel,Pending,PREFIX,FOLDERS,SLOTS,PARTS,batch_keys
import score

MODEL=BASE/'MODEL.json'
NATIVE=REPO/'THERMAL-G3_actual_host/native'
SOLVER=NATIVE/'b1_klu/ngspice'
OSDI=NATIVE/'models/ekv26_linux.osdi'
LIB=REPO/'THERMAL-G3_actual_host/execution/thermal_g3_q1/models/c05_ekv26_typ.lib'
KEYS=SOURCE/'F2_LOCAL_R1_KEYS.txt'
FINAL=HERE/'FREEZE.json'
OFFLINE=HERE/'ENGINEERING.json'
QUOTA=256*MiB
FROZEN=BASE/'OFFLINE_FREEZE.json'
ANCHOR=BASE/'parents'
SCOPE='F2_THERMAL_LOCAL_R1'
PRIOR=OUT/'F2_WARM_STAGE'
INHERITED=('01_transit','02_common')
SHARED=('F2.inc','observations.csv','incidence.csv','ports.csv','inputs.csv',
        'CONTRACT.json','BUDGET.json','fanout.csv')

def sha(p):
    import hashlib
    with p.open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()

def sources(case):
    require(case==CASE,'source selection')
    return [SOURCE/n for n in SHARED]+[SOURCE/case/'BENCH.cir',SOURCE/case/'ambient.inc',
        MODEL,OSDI,LIB,BASE/'README.md',FROZEN,BASE/'OFFLINE_TEST.json',BASE/'INHERITANCE.json']

def snapshot():
    frozen=read(FROZEN)
    require(frozen['base']==332 and frozen['provisional_ordinals']==[333] and frozen['new_starts']==0,'scope changed')
    paths={str(p.relative_to(BASE)) for p in BASE.rglob('*') if p.is_file()
           and p!=FROZEN and '__pycache__' not in p.parts}
    require(paths==set(frozen['identity']),'offline membership')
    out={}
    for rel,key in ((BASE,'identity'),(REPO,'dependencies')):
        for name,h in frozen[key].items():
            f=rel/name
            require(f.resolve()==f and f.is_relative_to(rel) and sha(f)==h,'F2 drift '+name)
            out[str(f.relative_to(ROOT))]=h
    out[str(FROZEN.relative_to(ROOT))]=sha(FROZEN)
    return out

def ledger(last):
    # Retain the previous on-host count convention. Ignore copied evidence.
    files=list(OUT.glob('*/STARTS.jsonl'))
    directories=('VESTIBULAR_D','VESTIBULAR_D_X','VESTIBULAR_D_X_THETA',
        'D3_X_THETA_A200','D3_X_THETA_A200_R1','D3_X_THETA_A200_R2','Z_THETA_BATCH1',
        'Z_THETA_BATCH2','E2_X_CDIR_STAGE','E2_F_ABLATION_STAGE','E3_Z_CDIR_STAGE',
        'E3_Z_CDIR_R_STAGE','E3A_STAGE','F1_WARM_STAGE','F2_WARM_STAGE',HERE.name)
    for d in directories:
        files.extend((OUT/d).glob('*/STARTS.jsonl'))
    counts=sorted(x['total'] for p in files for x in lines(p) if (x.get('total') or 0)>=296)
    require(counts==list(range(296,last+1)),'ledger gap/duplicate or late start')
    for p in Path('/proc').glob('[0-9]*/comm'):
        try:
            require(p.read_text().strip()!='ngspice','busy')
        except (FileNotFoundError,ProcessLookupError):
            pass
    return counts

def room():
    m=resources(HERE if HERE.exists() else OUT)
    m['admitted']=bool(m['free']>=768*MiB and m['tmp']>=1280*MiB and
                       m['ram']>=7168*MiB and (m['cgroup_max'] or 0)>=7168*MiB)
    return m

def admit():
    m=room()
    require(m['admitted'],'resource admission')
    return m

def check():
    require(HERE.resolve()==HERE and not HERE.is_symlink(),'runtime root')
    prior=OUT/'F1_WARM_STAGE'
    prev_freeze=sha(prior/'FREEZE.json')
    require(prev_freeze==sha(ANCHOR/'F1_FREEZE.json')=='5e1af6462af5422842162f3aca7c39c5c1ace307e9e0eca85756ef0e0a6f4545','F1 freeze')
    require(lines(prior/'SERIES.jsonl')[-1]['state']=='QUEUE_COMPLETE','F1 incomplete')
    for num,name in enumerate(('01_expand','02_focus'),328):
        d=prior/name
        v=read(d/'VERIFIED.json')
        require(v['ordinal']==num==read(d/'STARTS.jsonl')['total'] and v['index']['verified'] and
                v['raw']['final_archive_roundtrip_verified'] and v['raw']['accepted_order_time_verified'] and
                v['freeze']==prev_freeze==sha(d/'native/FREEZE.json') and
                sha(d/'STARTS.jsonl')==sha(ANCHOR/name/'STARTS.jsonl') and
                sha(d/'VERIFIED.json')==sha(ANCHOR/name/'VERIFIED.json') and
                sha(d/'native/scores/PAIR.json')==sha(ANCHOR/name/'PAIR.json')==v['pair_sha'] and
                sha(d/'native/scores/SCORE.json')==v['score_sha'],'F1 identity')
    m=read(MODEL)
    require(sha(SOLVER)==m['backend']['sha256'] and os.access(SOLVER,os.X_OK) and
            sha(OSDI)==m['OSDI'] and sha(LIB)==m['library'],'model identity')
    require(KEYS.read_text().splitlines()==batch_keys() and len(set(batch_keys()))==2102,'keys')
    require(len(gate.spec(SOURCE))==NV and len(score.devices())==238,'schema')
    previous=validate_inheritance()
    return dict(identity=snapshot(),quota=QUOTA,reserve_MiB=576,scope=SCOPE,prior=v['freeze'],
                inherited_freeze=previous,allowed_ordinal=333,experiment=EXPERIMENT)

def binding(case,identity):
    require(case in CASES,'unknown case')
    return dict(scope=SCOPE,case=case,freeze=identity,slots=SLOTS,
                reserve_MiB=576,prefix=PREFIX+case+'/')

def put(link,name,b):
    require(0<len(b)<=LIMIT,'object length')
    k=link.binding['prefix']+name
    require(link.transfer(k,meta(b),b)==b,'readback')
    return dict(key=k,verified=True,**meta(b))

def link_for(path,case,identity,log,minimum=36000):
    link=Channel(path,binding(case,identity),log)
    require(link.expiry>time.time()+minimum,'signature lifetime')
    return link

def remote(path):
    require(read(OFFLINE)==check(),'offline drift')
    ledger(FIRST-1)
    before=admit()
    signed=sha(path)
    ready=HERE/'COS_READY.json'
    require(not FINAL.exists() and not ready.exists(),'already sealed')
    log=HERE/'admission.jsonl'
    probes={}
    for c in CASES:
        link=link_for(path,c,sha(OFFLINE),log)
        require(len(link.keys)==SLOTS,"unexpected admission extension")
        if c==CASES[0]:
            # Offline receipt and thermal profiles as independent test objects.
            probe=PREFIX+'00_storage_probe/'
            for name,p in [('block-000000.bin',BASE/'OFFLINE_TEST.json'),
                           ('meta-000000.bin',SOURCE/'inputs.csv')]:
                b=p.read_bytes()
                link.transfer(probe+name,meta(b),b)
                probes[name]=meta(b)
            b=json.dumps(probes,sort_keys=True).encode()
            link.transfer(probe+'INDEX.json',meta(b),b)
        # Reproducible content for the original per-direction full-size transport gate.
        from hashlib import shake_256
        payload=shake_256((sha(OFFLINE)+c).encode()).digest(LIMIT)
        probes[c]=put(link,'transport.bin',payload)
    require(signed==sha(path) and read(OFFLINE)==check(),'admission drift')
    require(link.expiry>time.time()+36000,'renew before admission')
    save_new(ready,dict(signed_sha=signed,expires=link.expiry,initial_slots=len(link.keys),tests=probes,verified=True,
                        before=before,after=admit(),trace=sha(log)))
    save_new(FINAL,dict(offline=sha(OFFLINE),cos_ready=sha(ready),identity=snapshot()))
    print('FREEZE SHA256',sha(FINAL))

def verify(identity):
    require(sha(FINAL)==identity and read(OFFLINE)==check(),'freeze drift')
    require(read(FINAL)==dict(offline=sha(OFFLINE),cos_ready=sha(HERE/'COS_READY.json'),
                             identity=snapshot()),'batch drift')
    ready=read(HERE/'COS_READY.json')
    require(ready['verified'] and ready['trace']==sha(HERE/'admission.jsonl'),'missing admission')
    return ready

def publish(job,link,*,include_runtime=True):
    """Only signed metadata, no sparse RAW. Verify every tar member before INDEX."""
    files={str(p.relative_to(job)):p for p in sorted(job.rglob('*'))
           if not p.is_symlink() and p.is_file() and p.name!='accepted.raw'}
    for n in ('STARTS.jsonl','ADMISSION.json','PROBE.json','COVERAGE.json','transport.jsonl') if include_runtime else ():
        files[n]=job.parent/n
    for p in (job.parent/'PAUSES.jsonl',*job.parent.glob('ADD_*.txt')):
        if p.exists(): files[p.name]=p
    targets={n:sha(p) for n,p in files.items()}
    require(room()['tmp']>640*MiB+PARTS*LIMIT,'metadata scratch reserve')
    parts=[]
    import gzip
    with tempfile.TemporaryFile(dir='/tmp') as tmp:
        with gzip.GzipFile(fileobj=tmp,mode='wb',mtime=0) as gz, tarfile.open(fileobj=gz,mode='w|') as t:
            for n,p in files.items():
                m=tarfile.TarInfo(n)
                m.size=p.stat().st_size
                with p.open('rb') as f:
                    t.addfile(m,f)
        require(tmp.tell()<=PARTS*LIMIT,'metadata budget')
        tmp.seek(0)
        while b:=tmp.read(LIMIT):
            parts.append(put(link,f'meta-{len(parts):06}.bin',b))
        tmp.seek(0)
        for rec in parts:
            tmp.write(link.transfer(rec['key'],{k:rec[k] for k in ('bytes','sha256')}))
        tmp.seek(0)
        with tarfile.open(fileobj=tmp,mode='r:gz') as t:
            require(t.getnames()==list(targets),'tar membership')
            for n,h in targets.items():
                with t.extractfile(n) as member:
                    import hashlib
                    require(hashlib.file_digest(member,'sha256').hexdigest()==h,n)
    idx=put(link,'INDEX.json',json.dumps(parts,sort_keys=True).encode())
    require(link.transfer(idx['key'],{k:idx[k] for k in ('bytes','sha256')})==json.dumps(parts,sort_keys=True).encode(),'index GET')
    save_new(job.parent/'META_VERIFIED.json',dict(members=targets,index=idx,parts=parts))
    return idx

def stage(parent,case):
    job=parent/'native'
    job.mkdir()
    for src in [*sources(case),OFFLINE,FINAL,*CODE.glob('*.py')]:
        dst=job/('BENCH.cir' if src.suffix=='.cir' else src.name)
        save_new(dst,src.read_bytes())
        require(sha(dst)==sha(src),'stage drift')
    require(not (job/'approved.cmd').exists(),'stale gate')
    private=Path(tempfile.mkdtemp(prefix='bridge-f2-',dir='/tmp'))
    raw=job/'accepted.raw'
    raw.symlink_to(private/'accepted.raw')
    # ngspice opens this private, initially empty file with truncation.
    raw.resolve().touch(mode=0o600,exist_ok=False)
    return job,raw

def replacement_ok(link,replacement,need_more):
    require(replacement.binding==link.binding and replacement.keys[:len(link.keys)]==link.keys,'changed binding')
    if need_more:
        from channel import extension
        start=len(link.keys)
        require(replacement.keys[start:]==extension(link.binding['prefix'],start,start+1024),'wrong extension')
    else:
        require(replacement.keys==link.keys,'wrong renewal')

def wait_for_operator(parent,path,link,reason,wake):
    extend=reason=='KEYS_EXHAUSTED'
    if extend:
        from channel import extension
        start=len(link.keys)
        extra=extension(link.binding['prefix'],start,start+1024)
        require((start+1024)*LIMIT<10**11 and (start+1024)*ROWS<10**8,'recheck index precision before additional slots')
        save_new(parent/f'ADD_{start:06}.txt',('\n'.join(extra)+'\n').encode())

    """No automatic solver or worker restart after the bounded HTTP budget."""
    while True:
        while signal.sigtimedwait({wake},0) is not None:
            pass
        journal(parent/'PAUSES.jsonl',state=reason,supervisor=os.getpid())
        print(reason,'waiting for operator; supervisor',os.getpid(),flush=True)
        signal.sigwait({wake})
        try:
            replacement=link_for(path,link.binding['case'],link.binding['freeze'],link.logpath,0)
            replacement_ok(link,replacement,extend)
        except Exception as exc:
            reason='REVIEW_'+type(exc).__name__
            continue
        journal(parent/'PAUSES.jsonl',state='OPERATOR_RESUME',slots=len(replacement.keys),signed_sha=sha(path))
        return replacement

def supervise(watch,parent,path,link,wake):
    cap=watch.capture
    box=cap.spool
    log=cap.job/'solver.log'
    box.send(link)
    exited=False
    last_check=0
    while True:
        if not exited:
            state=watch.step()
            if state=='EXITED':
                exited=True
                save_new(cap.job/'DIAGNOSTICS.json',logs(log.read_text(errors='replace')))
                continue
            if time.monotonic()-last_check>=5:
                last_check=time.monotonic()
                require(not logs(log.read_text(errors='replace'))['fatal'],'fatal diagnostics')
        else:
            state=watch.finish()
            if state=='REBUILD_REQUIRED':
                return link
            if state=='DRAIN_REQUIRED' and len(box.records)>=box.slots:
                state='KEYS_EXHAUSTED'
        if state=='REMOTE_PENDING':
            box.thread.join()
            require(box.failure=='Pending','non-recoverable sender fault')
            link=wait_for_operator(parent,path,link,state,wake)
            require(not list(box.path.glob('*.writing')),'local transaction review')
            box.send(link)
        elif state=='KEYS_EXHAUSTED':
            # Drain or retain the ordered backlog. Keep the supervisor alive.
            box.seal()
            require(box.failure in (None,'Pending'),'identity fault at slot boundary')
            link=wait_for_operator(parent,path,link,state,wake)
            require(not list(box.path.glob('*.writing')),'local transaction review')
            box.slots=len(link.keys)
            box.closed=False
            box.send(link)
        else:
            time.sleep(.5)

class FinalChannel(Channel):
    """Retry only the outstanding GET/PUT after operator intervention, never score twice."""
    def transfer(self,k,expected,data=None):
        while True:
            try:
                return super().transfer(k,expected,data)
            except Pending:
                replacement=wait_for_operator(self.parent,self.path,self,'FINAL_REMOTE_PENDING',self.wake)
                self.objects=replacement.objects
                self.expiry=replacement.expiry

TRACE_NAMES=('solver.log','refinement_rows.tsv','refinement.tsv','attempts.tsv','truncations.tsv',
             'archive/commits.jsonl','archive/receipts.jsonl','archive/monitor.jsonl','transport.jsonl')

def compact(job):
    """Only newly published local duplicates. Keep original member names in remote metadata."""
    import hashlib, zstandard
    parent=job.parent
    require(parent.parent==HERE and parent.name in FOLDERS and job==parent/'native','compact scope')
    proof=read(parent/'META_VERIFIED.json')
    verified=read(parent/'VERIFIED.json')
    require(verified['index']==proof['index'] and verified['raw']['final_archive_roundtrip_verified'],'compact proof')
    for n in TRACE_NAMES:
        path=(parent if n=='transport.jsonl' else job)/n
        if not path.exists(): continue
        require(not path.is_symlink() and path.stat().st_nlink==1 and proof['members'][n]==sha(path),'trace identity')
        dst=path.with_name(path.name+'.zst')
        with path.open('rb') as src,dst.open('xb') as f:
            zstandard.ZstdCompressor().copy_stream(src,f)
            f.flush()
            os.fsync(f.fileno())
        h=hashlib.sha256()
        with dst.open('rb') as f,zstandard.ZstdDecompressor().stream_reader(f) as reader:
            while chunk:=reader.read(MiB): h.update(chunk)
        require(h.hexdigest()==proof['members'][n]==sha(path),'compressed local copy')
        journal(parent/'COMPACT.jsonl',member=n,original=h.hexdigest(),zst=sha(dst))
        syncdir(dst.parent)
        path.unlink()
        syncdir(dst.parent)
    save_new(parent/'STORAGE.json',dict(after=room(),local_bytes=sum(
        p.stat().st_blocks*512 for p in parent.rglob('*') if not p.is_symlink())))

def complete(parent,case,num,identity,watch,link):
    job=watch.capture.job
    root=watch.capture.path
    verify(identity)
    from bridge import numeric_review
    audit=numeric_review.audit(job,watch.capture.done,END)
    save_new(job/'NUMERIC.json',audit)
    cache=watch.capture.spool.cache
    try:
        result=score.score(watch.capture,link,case,job/'scores')
        receipts=watch.capture.spool.receipts
        usage=cache.report(watch.capture.spool.records)
        successful=[r for r in lines(parent/'transport.jsonl') if
                    r.get('method')=='GET' and r.get('status')==200 and '/block-' in r['key']]
        from collections import Counter
        hits=Counter(i for phase in usage['local_slots'].values() for i in phase)
        expected=Counter({r['key']:3-hits[i] for i,r in enumerate(receipts)})
        require(expected==Counter(r['key'] for r in successful) and
                sum(r['response_bytes'] for r in successful)==usage['successful_raw_get_bytes'],
                'COS receipt/traffic mismatch')
        usage['raw_get_200_count']=len(successful)
        save_new(root/'CACHE.json',usage)
    finally:
        cache.close()
    if case==CASES[-1]:
        prior=[read(ANCHOR/d/'PAIR.json') for d in ('01_expand','02_focus')]
        previous=validate_inheritance()
        prior.extend(verify_previous(c,previous) for c in INHERITED)
        require([v['case'] for v in prior]==['01_expand','02_focus',*INHERITED],'comparison parents')
        save_new(job/'scores/COMPARE.json',score.compare(*prior,read(job/'scores/PAIR.json')))
    raw=read(root/'REBUILT.json')
    save_new(root/'RAW_IDENTITY.json',raw)
    save_new(root/'TRAILING_BYTES.bin',b'')
    save_new(job/'ARCHIVED.json',raw)
    require(raw['accepted_order_time_verified'] and raw['accepted_order_rows']==raw['rows']-1,'accepted order extent')
    require(len(result['channels'])==238 and result['rows']==raw['rows'],'score extent')
    record=dict(cache_sha=sha(root/'CACHE.json'),pair_sha=sha(job/'scores/PAIR.json'),experiment=EXPERIMENT,ordinal=num,freeze=identity,
                raw=raw,blocks=len(watch.capture.spool.records),score_sha=sha(job/'scores/SCORE.json'))
    save_new(job/'IDENTITY.json',record)
    verify(identity)
    # Publication traffic cannot modify the transport log being archived.
    link.logpath=parent/'publication.jsonl'
    index=publish(job,link)
    save_new(parent/'VERIFIED.json',dict(index=index,**record))

    # Only the fresh native order file is released after signed metadata GET and tar replay.
    order=job/'accepted_order.bin'
    proof=read(parent/'META_VERIFIED.json')
    require(proof['members'][order.name]==sha(order) and proof['index']==index,'order evidence')
    save_new(parent/'ORDER_RECEIPT.json',dict(archive_member=order.name,sha256=sha(order),bytes=order.stat().st_size,index=index))
    order.unlink()
    syncdir(job)
    compact(job)

def run(case,identity,path,lock):
    # Block the wake signal before fork, consume it only in an explicit hold.
    signal.pthread_sigmask(signal.SIG_BLOCK,{signal.SIGUSR1})
    wake=signal.SIGUSR1
    require(case==CASE,'binding to case')
    num=FIRST+CASES.index(case)
    ready=verify(identity)
    ledger(num-1)
    require(case=='03_local' and num==333,'R1 scope')
    admit()
    parent=HERE/FOLDERS[num-FIRST]
    require(not parent.exists(),'case already claimed')
    link=link_for(path,case,identity,parent/'transport.jsonl')
    require(len(link.keys)==SLOTS,'initial slot set')
    require(len(link.keys)==ready['initial_slots'],'admitted slot count changed')
    # Renewal must retain the admitted key set.
    # The admission transport object is reverified before staging.
    parent.mkdir()
    syncdir(HERE)
    proc=None
    try:
        probe=ready['tests'][case]
        require(probe['key']==link.binding['prefix']+'transport.bin' and probe['bytes']==LIMIT,'probe')
        link.transfer(probe['key'],{k:probe[k] for k in ('bytes','sha256')})
        save_new(parent/'PROBE.json',put(link,'admission.json',FINAL.read_bytes()))
        save_new(parent/'COVERAGE.json',dict(keys=len(link.allowed),data_slots=len(link.keys),expires=link.expiry,signed_sha=sha(path)))
        job,raw=stage(parent,case)
        box=Outbox(job/'archive',link.binding,QUOTA)
        box.slots=len(link.keys)
        cap=CaptureF2(job,raw,box)
        backend=read(MODEL)['backend']
        cmd=[str(SOLVER),*backend['args']]
        env=dict(PATH=os.environ['PATH'],HOME=str(job),LC_ALL='C',**backend['env'])
        verify(identity)
        ledger(num-1)
        for src in [*sources(case),OFFLINE,FINAL,*CODE.glob('*.py')]:
            dst=job/('BENCH.cir' if src.suffix=='.cir' else src.name)
            require(sha(dst)==sha(src),'stage final drift')
        require(not os.path.lexists(job/'approved.cmd') and link.expiry>time.time()+36000 and cap.room(),'final admission')
        state=admit()
        save_new(parent/'ADMISSION.json',dict(case=case,ordinal=num,freeze=identity,resources=state,
                 columns=NV,end=END,threads=1,quota=QUOTA,supervisor=os.getpid()))
        with (job/'solver.log').open('xb') as log:
            proc=subprocess.Popen(cmd,cwd=job,env=env,stdout=log,stderr=subprocess.STDOUT,
                                  pass_fds=(lock.fileno(),))
            journal(parent/'STARTS.jsonl',run=EXPERIMENT,case=case,total=num,
                    pid=proc.pid,freeze=identity,cmd=cmd,timestamp=time.time(),resources=state)
            watch=Watch(proc,cap)
            link=supervise(watch,parent,path,link,wake)
        while True:
            try:
                final=FinalChannel(path,link.binding,link.logpath)
                replacement_ok(link,final,False)
                break
            except Pending:
                link=wait_for_operator(parent,path,link,'FINAL_REMOTE_PENDING',wake)
        final.parent,final.path,final.wake=parent,path,wake
        complete(parent,case,num,identity,watch,final)
    except BaseException as exc:
        # Never pass network errors through a finally/terminate path.
        if proc is not None and proc.returncode is None:
            try:
                os.kill(proc.pid,signal.SIGSTOP)
            except ProcessLookupError:
                pass
        journal(parent/'REVIEW.jsonl',pid=proc.pid if proc else None,error=type(exc).__name__,
                action='PRESERVE_NO_RELAUNCH')
        raise

def verify_previous(case,identity):
    folder=PRIOR/case
    v=read(folder/'VERIFIED.json')
    m=read(folder/'META_VERIFIED.json')
    launch,=lines(folder/'STARTS.jsonl')
    require(v['experiment']==launch['run']=='F2_THERMAL_'+case and
        v['ordinal']==launch['total']==330+INHERITED.index(case) and
        v['freeze']==launch['freeze']==identity and v['index']==m['index']==read(folder/'ORDER_RECEIPT.json')['index']
        and v['index']['verified'] and all(i['verified'] for i in m['parts'])
        and v['raw']['final_archive_roundtrip_verified'] and v['raw']['accepted_order_time_verified']
        and v['raw']['columns']==NV and abs(v['raw']['endpoint']-END)<1e-10
        and (folder/'STORAGE.json').exists() and not (folder/'REVIEW.jsonl').exists(),'unfinished predecessor')
    for f,k in [('PAIR','pair_sha'),('SCORE','score_sha')]:
        name='scores/'+f+'.json'
        require(sha(folder/'native'/name)==v[k]==m['members'][name],'score not verified')
    require(v['cache_sha']==m['members']['archive/CACHE.json']==sha(folder/'native/archive/CACHE.json'),'cache proof')
    pair=read(folder/'native/scores/PAIR.json')
    require(pair['case']==case and pair['data_ok'],'prior engineering review')
    return pair

def validate_inheritance():
    base=read(BASE/'INHERITANCE.json')
    old=base['previous_freeze']
    require(CASES==('03_local',) and FIRST==base['ordinal']==333 and EXPERIMENT==base['experiment'],'scope')
    require(sha(PRIOR/'FREEZE.json')==old and old=='f6e9390f52b65e0f7c65f4d0d037488aa58def148c52d4432e107927000c2fd3','batch identity')
    require(sha(KEYS)==base['key_sha'] and PREFIX.endswith('/f2-warm-bac-v1-r1/'),'separate destination')
    for c in INHERITED:
        d=PRIOR/c
        require(sha(d/'VERIFIED.json')==base['completed'][c]['verified_sha'] and
                sha(d/'native/FREEZE.json')==old and read(d/'native/archive/EXIT.json')['code']==0 and
                not read(d/'native/DIAGNOSTICS.json')['fatal'],'earlier qualification')
        verify_previous(c,old)
    stop=PRIOR/'03_local'
    launch,=lines(stop/'STARTS.jsonl')
    require(launch['total']==332 and launch['freeze']==old and not (stop/'VERIFIED.json').exists(),'interruption')
    for rel,h in base['interrupted']['stage_relative_files'].items():
        require(sha(stop/rel)==h,'#332 changed '+rel)
    for name,h in base['source'].items():
        f=CODE/name if name.endswith('.py') else (SOURCE/'03_local'/name if name in ('BENCH.cir','ambient.inc') else SOURCE/name)
        require(sha(f)==h==sha(stop/'native'/name),'changed science '+name)
    return old

def main():
    os.umask(0o077)
    parser=argparse.ArgumentParser()
    sub=parser.add_subparsers(dest='operation',required=True)
    sub.add_parser('check')
    seal=sub.add_parser('seal')
    seal.add_argument('offline_sha')
    sub.add_parser('admit').add_argument('signed',type=Path)
    start=sub.add_parser('start')
    start.add_argument('case',choices=CASES)
    start.add_argument('freeze')
    start.add_argument('signed',type=Path)
    start.add_argument('--approved-ordinal',type=int,required=True,choices=range(FIRST,FIRST+len(CASES)))
    args=parser.parse_args()
    if args.operation=='seal':
        require(sha(BASE/'OFFLINE_FREEZE.json')==args.offline_sha,'offline identity')
        ledger(FIRST-1)
        plan=check()
        HERE.mkdir(exist_ok=False)
        save_new(OFFLINE,plan)
        print(sha(OFFLINE))
        return
    if args.operation=='check':
        state=check()
        require(not OFFLINE.exists() or read(OFFLINE)==state,'offline drift')
        print(json.dumps(dict(offline=sha(FROZEN),resources=room(),ledger=ledger(FIRST-1),
                              native_starts=0,cos=False,launch_authorized=False)))
        return
    with (OUT/'JOINT_SERIES.lock').open('r') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        path=args.signed.resolve(strict=True)
        require(not path.is_relative_to(HERE) and not path.is_relative_to(REPO) and not path.is_relative_to(BASE),'external signatures only')
        if args.operation=='admit':
            remote(path)
        else:
            require(args.approved_ordinal==FIRST+CASES.index(args.case),'wrong authorized ordinal')
            run(args.case,args.freeze,path,lock)

if __name__=='__main__':
    main()
