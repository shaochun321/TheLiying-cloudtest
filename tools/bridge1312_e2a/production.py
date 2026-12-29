"""E2 forward ablation, independent single-case entry. Default check is offline and read-only."""
import argparse, fcntl, json, os, signal, subprocess, sys, tarfile, tempfile, time
from pathlib import Path
from bridge import (CODE, HERE, ROOT, REPO, OUT, SOURCE, MiB, LIMIT, NV,
                    Watch, Capture1312, Outbox, require, gate, read, lines, journal,
                    digest, meta, save_new, syncdir, resources, logs)
from channel import Channel, Pending, PREFIX, FOLDERS, SLOTS, PARTS, batch_keys
import score

OLD=OUT/'D3_X_THETA_A200_R2'
FORWARD=OUT/'Z_THETA_BATCH1'
PREVIOUS=OUT/'Z_THETA_BATCH2'
INCREMENT='4dd6b7017cbe230159ea1ec7be1e7771afe4c162614c4107e7c0e352e62b4fda'
PARENT='556f99d697e81866d799c5094c1b0ae26e14558e81ea05d22676e6af5fa75559'
CANDIDATE='dee66a5a910b1275de94195426b9fd0cc8a02f7b5cb1ca383fa83133dc846396'
CASES=('cut_sigma','cut_theta','cut_shunt')
FIRST=320
BASE=OUT/'E2_X_CDIR_STAGE'
DERIVED=OUT/'E2_F_ABLATION_OFFLINE'
LOCK='887da0d7eb86fa36f9994551c5f351691a66d5f282fa15235f936dc0cb9510dc'
REF='69496813e3cf30b80a31ad6c663b8faa26ef2b4329be1e6f9555072a0f246273'
MODEL = OUT/'joint_preflight/MODEL.json'
NATIVE = REPO/'THERMAL-G3_actual_host/native'
SOLVER = NATIVE/'b1_klu/ngspice'
OSDI = SOURCE/'ekv26_linux.osdi'
KEYS = DERIVED/'E2A_ALL_KEYS.txt'
FINAL = HERE/'FREEZE.json'
OFFLINE = HERE/'ENGINEERING.json'
QUOTA = 256*MiB
def sha(p):
    import hashlib
    with p.open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()

def sources(case):
    d=DERIVED/FOLDERS[CASES.index(case)]
    return [d/k for k in ('E2.inc','BENCH.cir','observations.csv','supply.csv','incidence.csv','bindings.csv')]+[
        SOURCE/k for k in ('op_check.py','f.pwl.inc','ekv26_linux.osdi','c05_ekv26_typ.lib')]+[
        DERIVED/'OFFLINE_FREEZE.json',DERIVED/'RAW_ORDER.json',MODEL]

def references():
    lock=DERIVED/'OFFLINE_FREEZE.json'
    require(sha(lock)==LOCK and sha(BASE/'FREEZE.json')==REF,'ablation/reference identity')
    manifest=read(lock)
    for k,target in manifest['references'].items():
        require(str((DERIVED/k).resolve(strict=True))==target,'reference drift')
    for identities in [manifest['identity'],read(BASE/'FREEZE.json')['identity']]:
        for k,h in identities.items():
            f=ROOT/k
            require(f.resolve()==f and sha(f)==h,'dependency '+k)
    files=[lock,*(ROOT/k for k in manifest['identity'])]
    for num,name in enumerate(('01_S','02_f','03_r'),317):
        d=BASE/name
        row,=lines(d/'STARTS.jsonl')
        v=read(d/'VERIFIED.json')
        require(row['total']==v['ordinal']==num and row['freeze']==v['freeze']==REF and
                row['run']==v['experiment'] and v['index']['verified'] and
                v['index']==read(d/'META_VERIFIED.json')['index'] and v['raw']['final_archive_roundtrip_verified']
                and v['score_sha']==sha(d/'native/scores/SCORE.json'),'E2 baseline')
        files.extend(d/k for k in ('STARTS.jsonl','VERIFIED.json','META_VERIFIED.json','native/scores/SCORE.json'))
    return files

def snapshot():
    paths=[*references(),HERE/"SPACE.json",KEYS,SOLVER,MODEL,REPO/'tools/archive193.py',*CODE.glob('*.py'),
           PREVIOUS/'recovery_315/INCREMENT.json',PREVIOUS/'01_r/PREFIX_VERIFIED.json',PREVIOUS/'02_r_ctrl/VERIFIED.json',
           PREVIOUS/'FREEZE.json',SOURCE/'OFFLINE_FREEZE.json',HERE/'OFFLINE_TEST.json',
           *(SOURCE/n for n in read(SOURCE/'OFFLINE_FREEZE.json')['identity']),
           *(PREVIOUS/d/'STARTS.jsonl' for d in ('01_r','02_r_ctrl'))]
    return {str(p.relative_to(ROOT)):sha(p) for p in sorted(set(paths))}

def ledger(last=None):
    files=list(OUT.glob('*/STARTS.jsonl'))
    for d in (OUT/'D3_X_THETA_A200',OUT/'D3_X_THETA_A200_R1',OLD,FORWARD,PREVIOUS,BASE,HERE,OUT/'VESTIBULAR_D_X_THETA',OUT/'VESTIBULAR_D_X',OUT/'VESTIBULAR_D'):
        files.extend(d.glob('*/STARTS.jsonl'))
    counts=sorted(x['total'] for p in files for x in lines(p) if (x.get('total') or 0)>=296)
    if last is None: last=max(counts)
    require(319<=last<=322 and counts==list(range(296,last+1)), 'ledger gap/duplicate or late start')
    for p in Path('/proc').glob('[0-9]*/comm'):
        try:
            require(p.read_text().strip()!='ngspice','busy')
        except (FileNotFoundError,ProcessLookupError):
            pass
    return counts

def room():
    m=resources(HERE)
    m['admitted']=bool(m['free']>=768*MiB and m['tmp']>=1280*MiB and
                       m['ram']>=7168*MiB and (m['cgroup_max'] or 0)>=7168*MiB)
    return m

def admit():
    m=room()
    require(m['admitted'],'resource admission')
    return m

def check():
    require(HERE.resolve()==HERE and HERE.is_dir() and not HERE.is_symlink(),'runtime root')
    require(sys.byteorder=='little' and os.uname().machine=='x86_64' and
            os.access(SOLVER,os.X_OK),'platform/backend')
    require(sha(SOURCE/'OFFLINE_FREEZE.json')==CANDIDATE,'E2 lock')
    lock=read(SOURCE/'OFFLINE_FREEZE.json')
    for n,h in lock['identity'].items():
        f=SOURCE/n
        require(f.resolve()==f and sha(f)==h,'E2 drift '+n)
    require(sha(PREVIOUS/'FREEZE.json')==PARENT,'previous batch')
    require(sha(PREVIOUS/'recovery_315/INCREMENT.json')==INCREMENT and
            read(PREVIOUS/'01_r/PREFIX_VERIFIED.json')['status']=='INTERRUPTED_PREFIX_VERIFIED' and
            read(PREVIOUS/'02_r_ctrl/VERIFIED.json')['increment']==INCREMENT,'prior handoff')
    for num,name in enumerate(('01_r','02_r_ctrl'),315):
        row,=lines(PREVIOUS/name/'STARTS.jsonl')
        require(row['total']==num and row['freeze']==PARENT,'parent ledger')
    m=read(MODEL)
    require(sha(SOLVER)==m['backend']['sha256']=='d98c63cd0ca906f34c7d886e59e4d90025ce50149867c51cffbd79b112aa85eb'
            and sha(OSDI)==m['OSDI'] and sha(SOURCE/'c05_ekv26_typ.lib')==m['library'],'model identity')
    require(m['backend']['args']==['-b','BENCH.cir'] and m['backend']['env']==
            dict(TG3_RUN189_TRACE='1',OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1'),'environment')
    require(KEYS.read_text().splitlines()==batch_keys() and len(set(batch_keys()))==6300,'key set')
    require(len(gate.gates())==222 and len(gate.spec(SOURCE))==NV and len(score.devices())==250,'schema')
    require(read(HERE/'OFFLINE_TEST.json')['passed'] is True,'fixture')
    for folder in FOLDERS:
        d=DERIVED/folder
        require(list(gate.spec(d).items())==list(gate.spec(SOURCE).items()) and len(score.devices(d))==250,'schema drift')
    return dict(identity=snapshot(),quota=QUOTA,reserve_MiB=576,scope='E2_F_ABLATION',prior=REF)

def binding(case,identity):
    folder=FOLDERS[CASES.index(case)]
    return dict(scope='E2_F_ABLATION',case=case,freeze=identity,slots=SLOTS,
                reserve_MiB=576,prefix=PREFIX+folder+'/')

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
            # Offline receipt and motion table as independent test objects.
            probe=PREFIX+'00_storage_probe/'
            for name,p in [('block-000000.bin',HERE/'OFFLINE_TEST.json'),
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
    save_new(ready,dict(signed_sha=signed,expires=link.expiry,tests=probes,verified=True,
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
    private=Path(tempfile.mkdtemp(prefix='bridge1312-e2-',dir='/tmp'))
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

def previous(case,identity):
    for i,name in enumerate(FOLDERS):
        folder=HERE/name
        if CASES[i]==case or not folder.exists():continue
        row,=lines(folder/'STARTS.jsonl')
        rec=read(folder/'VERIFIED.json')
        require(rec['experiment']=='E2_F_ABLATION_'+CASES[i] and rec['freeze']==identity and
                rec['ordinal']==row['total'] and row['freeze']==identity and row['case']==CASES[i] and rec['index']['verified'] and
                rec['raw']['final_archive_roundtrip_verified'] and
                rec['index']==read(folder/'META_VERIFIED.json')['index'] and
                rec['score_sha']==sha(folder/'native/scores/SCORE.json') and
                (folder/'STORAGE.json').is_file(),'prior incomplete')
        require(not (folder/'REVIEW.jsonl').exists(),'previous case needs review')

def complete(parent,case,num,identity,watch,link):
    job=watch.capture.job
    root=watch.capture.path
    verify(identity)
    previous(case,identity)
    from bridge import numeric_review
    audit=numeric_review.audit(job,watch.capture.done,2.4)
    save_new(job/'NUMERIC.json',audit)
    result=score.score(watch.capture,link,case,job/'scores')
    raw=read(root/'REBUILT.json')
    save_new(root/'RAW_IDENTITY.json',raw)
    save_new(root/'TRAILING_BYTES.bin',b'')
    save_new(job/'ARCHIVED.json',raw)
    require(raw['accepted_order_time_verified'] and raw['accepted_order_rows']==raw['rows']-1,'accepted order extent')
    require(len(result['channels'])==250 and result['rows']==raw['rows'],'score extent')
    record=dict(experiment='E2_F_ABLATION_'+case,ordinal=num,freeze=identity,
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
    num=ledger()[-1]+1
    require(num<=322,"budget")
    ready=verify(identity)
    ledger(num-1)
    admit()
    previous(case,identity)
    parent=HERE/FOLDERS[CASES.index(case)]
    require(not parent.exists(),'case already claimed')
    link=link_for(path,case,identity,parent/'transport.jsonl')
    require(len(link.keys)==SLOTS,'initial slot set')
    # A fresh signature set may renew the same initial keys between jobs.
    # The admission transport object is reverified before staging.
    parent.mkdir()
    syncdir(HERE)
    proc=None
    try:
        probe=ready['tests'][case]
        require(probe['key']==link.binding['prefix']+'transport.bin' and probe['bytes']==LIMIT,'probe')
        link.transfer(probe['key'],{k:probe[k] for k in ('bytes','sha256')})
        save_new(parent/'PROBE.json',put(link,'admission.json',FINAL.read_bytes()))
        save_new(parent/'COVERAGE.json',dict(keys=len(link.allowed),expires=link.expiry,signed_sha=sha(path)))
        job,raw=stage(parent,case)
        box=Outbox(job/'archive',link.binding,QUOTA)
        cap=Capture1312(job,raw,box)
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
                 columns=NV,end=2.4,threads=1,quota=QUOTA,supervisor=os.getpid()))
        with (job/'solver.log').open('xb') as log:
            proc=subprocess.Popen(cmd,cwd=job,env=env,stdout=log,stderr=subprocess.STDOUT,
                                  pass_fds=(lock.fileno(),))
            journal(parent/'STARTS.jsonl',run='E2_F_ABLATION_'+case,case=case,total=num,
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

def main():
    os.umask(0o077)
    parser=argparse.ArgumentParser()
    sub=parser.add_subparsers(dest='operation',required=True)
    sub.add_parser('check')
    sub.add_parser('admit').add_argument('signed',type=Path)
    start=sub.add_parser('start')
    start.add_argument('case',choices=CASES)
    start.add_argument('freeze')
    start.add_argument('signed',type=Path)
    args=parser.parse_args()
    if args.operation=='check':
        require(read(OFFLINE)==check(),'offline drift')
        print(json.dumps(dict(offline=sha(OFFLINE),resources=room(),ledger=ledger(),
                              native_starts=0,cos=False,launch_authorized=False)))
        return
    with (OUT/'JOINT_SERIES.lock').open('r') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        path=args.signed.resolve(strict=True)
        require(not path.is_relative_to(HERE) and not path.is_relative_to(REPO),'external signatures only')
        if args.operation=='admit':
            remote(path)
        else:
            run(args.case,args.freeze,path,lock)

if __name__=='__main__':
    main()
