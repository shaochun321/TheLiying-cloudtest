"""A200 R2, independent single-case entry. Default check is offline and read-only."""
import argparse, fcntl, json, os, signal, subprocess, sys, tarfile, tempfile, time
from pathlib import Path
from bridge import (CODE, HERE, ROOT, REPO, OUT, SOURCE, MiB, LIMIT, NV,
                    Watch, Capture853, Outbox, require, gate, read, lines, journal,
                    digest, meta, save_new, syncdir, resources, logs)
from channel import Channel, Pending, PREFIX, FOLDERS, SLOTS, PARTS, batch_keys
import score

OLD = OUT/'D3_X_THETA_A200_R1'
MINI = OUT/'NGSPICE_ARCHIVE_MINI_VERIFY'
LIVE = MINI/'bridge_853/live_1'
MODEL = OUT/'joint_preflight/MODEL.json'
NATIVE = REPO/'THERMAL-G3_actual_host/native'
SOLVER = NATIVE/'b1_klu/ngspice'
OSDI = NATIVE/'models/ekv26_linux.osdi'
KEYS = HERE/'A200_R2_KEYS.txt'
FINAL = HERE/'FREEZE.json'
OFFLINE = HERE/'ENGINEERING.json'
QUOTA = 256*MiB
FROZEN = {
    SOURCE:'96e57172391abe091ea82fc37c8cc9d44e73b52d45d8038cc9121ac9bfa6d9df',
    OLD:'0883b6aee04028bbd44fa33227652ebc4cf21459e1d02e0c3504ffe62059cbe8',
    MINI:'5f75c7f75f05134c70600135c2379c14a62b6d7faa0423a95ed8b4984be798e1'}
SHARED = ('X_THETA.inc','X_THETA_observations.csv','X_THETA_cards.csv',
          'c05_ekv26_typ.lib','op_check.py','gate.py','score.py','timing.py',
          'projection.py','X_PROTOCOL.md','RUNTIME.md')

def sha(p):
    return digest(p.read_bytes())

def sources(case):
    return [SOURCE/n for n in (*SHARED,case+'.cir',case+'.pwl.inc')]+[OSDI,MODEL]

def snapshot():
    paths=[KEYS,SOLVER,REPO/'tools/archive193.py',*CODE.glob('*.py'),
           LIVE/'RESULT.json',LIVE/'before_release.json',LIVE/'transport.jsonl',
           LIVE.parent/'local_308/receipts.jsonl',MINI/'STARTS.jsonl',*(d/'FREEZE.json' for d in FROZEN),
           *sources('f'),*sources('r')]
    return {str(p.relative_to(ROOT)):sha(p) for p in sorted(set(paths))}

def ledger(last):
    files=list(OUT.glob('*/STARTS.jsonl'))
    for d in (SOURCE,OLD,HERE,OUT/'VESTIBULAR_D_X_THETA',OUT/'VESTIBULAR_D_X',OUT/'VESTIBULAR_D'):
        files.extend(d.glob('*/STARTS.jsonl'))
    counts=sorted(x['total'] for p in files for x in lines(p) if (x.get('total') or 0)>=296)
    require(counts==list(range(296,last+1)), 'ledger gap/duplicate or late start')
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
    checked={}
    for d,h in FROZEN.items():
        freeze=d/'FREEZE.json'
        require(sha(freeze)==h,'old freeze')
        entries=read(freeze)
        for k,v in entries.items():
            require(sha(ROOT/k)==v,k)
        checked[d.name]=len(entries)
    for name in (*SHARED,'f.cir','f.pwl.inc'):
        require(sha(SOURCE/name)==sha(OLD/name), name)
    m=read(MODEL)
    require(sha(SOLVER)==m['backend']['sha256'] and sha(OSDI)==m['OSDI']
            and sha(SOURCE/'c05_ekv26_typ.lib')==m['library'],'model identity')
    cols=gate.spec(SOURCE)
    require(len(cols)==NV and len(gate.ready(dict.fromkeys(cols,1)))==152 and
            len(score.devices())==130 and score.T2==0.8,'protocol')
    for c in 'fr':
        body=(SOURCE/(c+'.cir')).read_text()
        require(f'.include "{c}.pwl.inc"' in body and '.tran 5e-06 2.4 0 0.000125' in body
                and 'shell python3 -B op_check.py' in body and 'if op_verified' in body,'deck')
    result=read(LIVE/'RESULT.json')
    require(result['equal_before_and_after'] and result['queued_bytes']==0 and
            result['shape']==[159,853] and result['receipts']==1,'fragment')
    require(KEYS.read_text().splitlines()==batch_keys() and len(set(batch_keys()))==3113,'keys')
    require(len(batch_keys())==len(set(batch_keys())) and
            not any('x-theta-a200-v1' in k or 'bridge853-v1' in k for k in batch_keys()),'stale keys')
    return dict(identity=snapshot(),historical_files=checked,quota=QUOTA,reserve_MiB=576,
                columns=NV,op_gates=152,Id=130,keys=len(batch_keys()))

def binding(case,identity):
    folder=FOLDERS['fr'.index(case)]
    return dict(scope='D3_X_THETA_A200_R2',case=case,freeze=identity,slots=SLOTS,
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
    ledger(310)
    before=admit()
    signed=sha(path)
    ready=HERE/'COS_READY.json'
    require(not FINAL.exists() and not ready.exists(),'already sealed')
    log=HERE/'admission.jsonl'
    probes={}
    for c in 'fr':
        link=link_for(path,c,sha(OFFLINE),log)
        if c=='f':
            # Real witness and receipt only. No synthetic archive or additional solver.
            probe=PREFIX+'00_storage_probe/'
            for name,p in [('block-000000.bin',LIVE/'RESULT.json'),
                           ('meta-000000.bin',LIVE/'before_release.json')]:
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

def publish(job,link):
    """Only signed metadata, no sparse RAW. Verify every tar member before INDEX."""
    files={str(p.relative_to(job)):p for p in sorted(job.rglob('*'))
           if not p.is_symlink() and p.is_file() and p.name!='accepted.raw'}
    for n in ('STARTS.jsonl','ADMISSION.json','PROBE.json','COVERAGE.json','transport.jsonl'):
        files[n]=job.parent/n
    targets={n:sha(p) for n,p in files.items()}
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
                require(digest(t.extractfile(n).read())==h,n)
    idx=put(link,'INDEX.json',json.dumps(parts,sort_keys=True).encode())
    save_new(job.parent/'META_VERIFIED.json',dict(members=targets,index=idx,parts=parts))
    return idx

def stage(parent,case):
    job=parent/'native'
    job.mkdir()
    for src in [*sources(case),OFFLINE,FINAL,*CODE.glob('*.py')]:
        dst=job/('BENCH.cir' if src.suffix=='.cir' else src.name)
        save_new(dst,src.read_bytes())
        require(sha(dst)==sha(src),'stage drift')
    save_new(job/'approved.cmd',b'*ng_script\nlet op_verified = 0\n')
    private=Path(tempfile.mkdtemp(prefix='bridge853-',dir='/tmp'))
    raw=job/'accepted.raw'
    raw.symlink_to(private/'accepted.raw')
    # ngspice opens this private, initially empty file with truncation.
    raw.resolve().touch(mode=0o600,exist_ok=False)
    return job,raw

def wait_for_operator(parent,path,link,reason,wake):
    """No automatic solver or worker restart after the bounded HTTP budget."""
    while True:
        while signal.sigtimedwait({wake},0) is not None:
            pass
        journal(parent/'PAUSES.jsonl',state=reason,supervisor=os.getpid())
        print(reason,'waiting for operator; supervisor',os.getpid(),flush=True)
        signal.sigwait({wake})
        try:
            replacement=link_for(path,link.binding['case'],link.binding['freeze'],link.logpath,0)
            require(replacement.binding==link.binding,'changed binding')
        except Exception as exc:
            reason='REVIEW_'+type(exc).__name__
            continue
        journal(parent/'PAUSES.jsonl',state='OPERATOR_RESUME',signed_sha=sha(path))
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
            if state=='DRAIN_REQUIRED' and len(box.records)>=box.identity['slots']:
                state='KEYS_EXHAUSTED'
        if state=='REMOTE_PENDING':
            box.thread.join()
            link=wait_for_operator(parent,path,link,state,wake)
            require(not list(box.path.glob('*.writing')),'local transaction review')
            box.send(link)
        elif state=='KEYS_EXHAUSTED':
            raise RuntimeError('signed slots exhausted; preserve PID and review')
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

def complete(parent,case,num,identity,watch,link):
    job=watch.capture.job
    root=watch.capture.path
    verify(identity)
    cache,vectors=watch.verified_reader(link)
    try:
        raw=read(root/'REBUILT.json')
        require(vectors.n==raw['rows'] and len(vectors)==NV,'reader extent')
        save_new(root/'RAW_IDENTITY.json',raw)
        save_new(root/'TRAILING_BYTES.bin',b'')
        save_new(job/'ARCHIVED.json',raw)
        result=score.score(vectors,case,job/'scores')
    finally:
        cache.f.close()
    require(len(result['channels'])==130 and result['rows']==raw['rows'],'score extent')
    record=dict(experiment='D3_X_THETA_A200_R2_'+case,ordinal=num,freeze=identity,
                raw=raw,blocks=len(watch.capture.spool.records),score_sha=sha(job/'scores/SCORE.json'))
    save_new(job/'IDENTITY.json',record)
    verify(identity)
    # Publication traffic cannot modify the transport log being archived.
    link.logpath=parent/'publication.jsonl'
    index=publish(job,link)
    save_new(parent/'VERIFIED.json',dict(index=index,**record))
    target=result['directions'][case]
    eligible=target['late_read']==score.YES and target['isolation_eligible'] and result['por_ok']
    save_new(parent/'HANDOFF.json',dict(eligible=bool(eligible),freeze=identity,
             verified=sha(parent/'VERIFIED.json'),late_read=target['late_read'],
             isolation=target['isolation_eligible'],por=result['por_ok'],science_pending=True))

def run(case,identity,path,lock):
    # Block the wake signal before fork, consume it only in an explicit hold.
    signal.pthread_sigmask(signal.SIG_BLOCK,{signal.SIGUSR1})
    wake=signal.SIGUSR1
    num=311+'fr'.index(case)
    ready=verify(identity)
    ledger(num-1)
    admit()
    if case=='r':
        prior=HERE/FOLDERS[0]
        hand=read(prior/'HANDOFF.json')
        prev=read(prior/'VERIFIED.json')
        require(hand['eligible'] is True and hand['verified']==sha(prior/'VERIFIED.json') and
                hand['freeze']==prev['freeze']==identity and prev['ordinal']==311 and
                prev['score_sha']==sha(prior/'native/scores/SCORE.json') and
                prev['index']['verified'] and prev['raw']['final_archive_roundtrip_verified'],
                'forward handoff not eligible')
    parent=HERE/FOLDERS[num-311]
    require(not parent.exists(),'case already claimed')
    link=link_for(path,case,identity,parent/'transport.jsonl')
    require(ready['signed_sha']==sha(path),'changed signature file')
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
        cap=Capture853(job,raw,box)
        backend=read(MODEL)['backend']
        cmd=[str(SOLVER),*backend['args']]
        env=dict(PATH=os.environ['PATH'],HOME=str(job),LC_ALL='C',**backend['env'])
        verify(identity)
        ledger(num-1)
        require(link.expiry>time.time()+36000 and cap.room(),'final admission')
        state=admit()
        save_new(parent/'ADMISSION.json',dict(case=case,ordinal=num,freeze=identity,resources=state,
                 columns=NV,end=2.4,threads=1,quota=QUOTA,supervisor=os.getpid()))
        with (job/'solver.log').open('xb') as log:
            proc=subprocess.Popen(cmd,cwd=job,env=env,stdout=log,stderr=subprocess.STDOUT,
                                  pass_fds=(lock.fileno(),))
            journal(parent/'STARTS.jsonl',run='D3_X_THETA_A200_R2_'+case,case=case,total=num,
                    pid=proc.pid,freeze=identity,cmd=cmd,timestamp=time.time(),resources=state)
            watch=Watch(proc,cap)
            link=supervise(watch,parent,path,link,wake)
        final=FinalChannel(path,link.binding,link.logpath)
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
    start.add_argument('case',choices=('f','r'))
    start.add_argument('freeze')
    start.add_argument('signed',type=Path)
    args=parser.parse_args()
    if args.operation=='check':
        require(read(OFFLINE)==check(),'offline drift')
        print(json.dumps(dict(offline=sha(OFFLINE),resources=room(),ledger=ledger(310),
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
