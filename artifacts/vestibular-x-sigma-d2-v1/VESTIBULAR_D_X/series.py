from stream import *
import gate,measure,fcntl,signal,subprocess,re,shutil,traceback
G=2**30
CASES=[('Rp',2.4),('Rm',2.4),('S',2.4)]
prior=O/'ZX_N_303'
last=prior/'run-303'
probe_dir=D/'00_storage_probe'
model=O/'joint_preflight/MODEL.json'
binary=old.BACKEND/'ngspice'
osdi=old.HOST/'native/models'/old.OSDI
freeze=D/'FREEZE.json'
def deck(case,end):
 body=(C/('X_SIGMA_'+case+'.cir')).read_text()
 assert body.endswith('.end\n') and '.control' not in body
 obs=gate.spec(C)
 lines=[body[:-5].rstrip(),'.temp 20','.options klu method=gear reltol=1e-5 abstol=1e-16 trtol=1',f'.tran 5e-06 {end} 0 0.000125','.control','pre_osdi ./ekv26_linux.osdi','set num_threads=1','set filetype=binary','echo TG3_READY_OP_ATTEMPTED','save all']
 lines+=['save '+n[2:-1] for n in obs if n.startswith('i(@')]
 lines+=['op','write READY_OP.raw all','let op_verified = 0','shell python3 -B gate.py','source approved.cmd','delete all']
 lines+=['save '+(n[2:-1] if n.startswith('i(@') else n) for n in obs if n!='time']
 lines+=['if op_verified','echo TG3_OP_VERIFIED','echo TG3_READY_TRANSIENT_STARTED','run accepted.raw','rusage all','end','quit','.endc','.end']
 return '\n'.join(lines)+'\n'
def check_base(remote=True):
 assert sys.byteorder=='little' and os.uname().machine=='x86_64'
 csum=(C/'SHA256SUMS.txt').read_text().splitlines()
 assert len(csum)==53
 for line in csum:
  h,k=line.split('  ');assert sha(C/k)==h,k
 m=read(model)
 assert sha(binary)==m['backend']['sha256'] and sha(osdi)==m['OSDI'] and sha(C/old.LIB)==m['library']
 assert 'Id A Drain current' in m['descriptor']
 assert read(prior/'STARTS.jsonl')['total']==296 and read(prior/'STARTS.jsonl')['freeze']==sha(last/'FREEZE.json')==sha(KIT/'FREEZE.json')
 for k,h in read(last/'VERIFIED.json').items():assert sha(last/k)==h
 assert read(last/'REMOTE_VERIFIED.json')['raw']['final_archive_roundtrip_verified']
 z=O/'VESTIBULAR_D_R1'
 assert read(z/'FINISHED.json')==dict(total=300,freeze=sha(z/'FREEZE_R1.json'))
 for k,h in read(z/'FREEZE_R1.json').items():assert sha(W/k)==h,k
 for num in (297,299,300):
  info=read(D/'replay'/f'{num}.json')
  assert info['status']=='PASS' and info['scorer']==sha(D/'measure_corrected.py')
 import csv
 with (O/'D45_REVIEW/X_static.csv').open(encoding='utf-8-sig') as f:
  rows=list(csv.DictReader(f))
 assert list(gate.spec(C))==[r['candidate_raw_name'] for r in rows]
 assert set(measure.names())=={r['candidate_raw_name'] for r in rows if r['mapping'] in ('same','candidate')}
 assert len(measure.names())==110
 assert all(read(D/'replay'/f'{n}.json')['corrected_windows']==sha(D/'replay'/f'{n}.corrected.json') for n in [297,299,300])
 if remote:assert read(probe_dir/'VERIFIED.json')['source']==sha(D/'stream.py')
 assert set(measure.names())<=set(gate.spec(C))
 assert len(gate.ready(dict.fromkeys(gate.spec(C),1.0)))==65
def seal():
 check_base()
 assert not freeze.exists() and read(D/'COS_READY.json')['verified'] and read(D/'LOCAL.json')['passed']
 for case,end in CASES:
  assert (D/(case+'.cir')).read_text()==deck(case,end)
 from offline import paths,verify_candidate
 verify_candidate()
 files=paths()+[D/'OFFLINE_FREEZE.json',D/'COS_READY.json',probe_dir/'VERIFIED.json',probe_dir/'COVERAGE.json',probe_dir/'transport.jsonl',*(D/'pretransfer').glob('*/transport.jsonl')]
 for mod in tuple(sys.modules.values()):
  name=getattr(mod,'__file__',None)
  if name and str(name).startswith('/workspace/') and str(name).endswith('.py'):files.append(Path(name))
 save(freeze,{str(p.relative_to(W)):sha(p) for p in sorted(set(files))})
 print('Frozen',len(read(freeze)),sha(freeze),flush=True)
def verify(identity):
 assert sha(freeze)==identity
 for k,h in read(freeze).items():assert sha(W/k)==h,k
def ledger(i):
 counts=[json.loads(s).get('total') or 0 for p in O.glob('*/STARTS.jsonl') for s in p.read_text().splitlines() if s.strip()]
 for p in list(D.glob('*/STARTS.jsonl'))+list((O/'VESTIBULAR_D').glob('*/STARTS.jsonl')):
  counts.extend(json.loads(s)['total'] for s in p.read_text().splitlines() if s.strip())
 assert max(counts)==300+i and all(counts.count(c)==1 for c in range(296,301+i))
 for comm in Path('/proc').glob('[0-9]*/comm'):
  try:assert comm.read_text().strip()!='ngspice','busy'
  except (FileNotFoundError,ProcessLookupError):pass
def admit(p):
 state=old.resources(p)
 assert state['free']>=1.25*G and state['ram']>=7*G,state
 assert state['cgroup_max']>=7*G,state
 assert read(p/'COVERAGE.json')['expires']>time.time()+36000
 return state
class Watch:
 def __init__(self,j):
  self.j=j;self.proc=None;self.paused=False;self.last=0;self.arch=None
 def __call__(self,p):
  r=old.resources(p)
  raw=self.j/'accepted.raw'
  size=raw.stat() if raw.exists() else None
  b=size.st_blocks*512 if size else 0
  now=time.monotonic()
  if self.proc is not None and self.proc.poll() is None:
   if not self.paused and (b>350*2**20 or r['ram']<2*G or r['free']<640*2**20):
    self.proc.send_signal(signal.SIGSTOP);self.paused=True
    journal(self.j/'pressure.jsonl',action='pause',allocated=b,**r)
   if self.paused and b<192*2**20:
    if r['free']<640*2**20 or r['ram']<2*G:raise OSError('reserve unsafe after drain')
    self.proc.send_signal(signal.SIGCONT);self.paused=False
    journal(self.j/'pressure.jsonl',action='continue',allocated=b,**r)
  if now-self.last>=5:
   journal(self.j/'resources.jsonl',allocated=b,logical=size.st_size if size else 0,committed=self.arch.done if self.arch else 0,**r)
   self.last=now
   if self.proc is not None:
    diag=old.logs((self.j/'solver.log').read_text(errors='replace'))
    if diag['fatal']:
     save(self.j/'DIAGNOSTICS.json',diag)
     raise RuntimeError('fatal diagnostics')
  if r['free']<G/2 or r['ram']<2*G:raise OSError('insufficient reserve')
  return r
def launch(j,w,lock,case,end,i,identity):
 p=j.parent
 cmd=[str(binary),'-b','BENCH.cir']
 env=dict(PATH=os.environ['PATH'],HOME=str(j),LC_ALL='C',**read(model)['backend']['env'])
 raw=j/'accepted.raw';arch=None
 with (j/'solver.log').open('xb') as log:
  verify(identity);ledger(i);r=admit(p)
  proc=w.proc=subprocess.Popen(cmd,cwd=j,env=env,stdout=log,stderr=subprocess.STDOUT,pass_fds=(lock.fileno(),))
  try:
   journal(p/'STARTS.jsonl',run='X_SIGMA_'+case,case=case,pid=proc.pid,total=301+i,freeze=identity,cmd=cmd,resources=r)
   print('START',case,proc.pid,301+i,flush=True)
   while True:
    done=proc.poll() is not None
    w(p)
    if arch is None and raw.exists():
     with raw.open('rb') as f:
      buf=f.read(2000000)
     h,sep,payload=buf.partition(b'Binary:\n')
     if sep and arch is None:
      cols,_=gate.parse(h)
      assert len(cols)==len(dict(cols))==468 and dict(cols)==gate.spec(j) and cols[0]==('time','time')
     if sep and len(payload)>=3744:
      gate.compare(j,h+sep,payload[:3744])
      arch=w.arch=Checked(raw,j/'archive')
      print('FIRST_OK',case,flush=True)
     elif not sep and len(buf)>=2000000:raise ValueError('invalid header')
    if done:break
    if arch:arch.poll()
    time.sleep(.5 if arch else .2)
  finally:
   if proc.poll() is None:
    proc.terminate()
    if w.paused:proc.send_signal(signal.SIGCONT)
   code=proc.wait()
   save(j/'EXIT.json',dict(code=code))
 text=(j/'solver.log').read_text(errors='replace')
 diag=old.logs(text);save(j/'DIAGNOSTICS.json',diag)
 assert code==0 and not diag['fatal'] and arch is not None
 marks=['TG3_READY_OP_ATTEMPTED','TG3_OP_VERIFIED','TG3_READY_TRANSIENT_STARTED']
 assert all(text.count(x)==1 for x in marks) and [text.index(x) for x in marks]==sorted(text.index(x) for x in marks)
 h,nv,n,cols=header(raw)
 assert n>1 and nv==468 and raw.stat().st_size==len(h)+n*3744
 assert re.sub(rb'No. Points: *\d+ *',b'',arch.h)==re.sub(rb'No. Points: *\d+ *',b'',h)
 assert list(map(int,re.findall(r'No\. of Data Rows\s*:\s*(\d+)',text)))==[1,n]
 assert re.findall(r'Accepted timepoints\s*=\s*(\d+)',text)==[str(n)]
 arch.poll(final=True)
 assert arch.done==n and abs(arch.last_time-end)<=1e-9
 save(j/'COMPLETED.json',dict(case=case,points=n,columns=nv,endpoint=arch.last_time,freeze=identity))
 arch.projection=measure.Projection(cols,n)
 raw_id=arch.finish()
 assert raw_id['header_count_consistent'] and raw_id['final_archive_roundtrip_verified']
 save(j/'ARCHIVED.json',raw_id)
 arch.projection.score(j,case)
 verify(identity)
 index=publish(j)
 save(j/'VERIFIED.json',dict(index=index,raw=raw_id,freeze=identity,blocks=len(arch.blocks),windows_sha=sha(j/'WINDOWS.json'),scientific='X_SIGMA_D2'))
 print('VERIFIED',case,raw_id['reconstructed_raw_sha256'],flush=True)
def series(signed,identity):
 with (O/'JOINT_SERIES.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
  verify(identity);check_base();ledger(0)
  assert read(D/'COS_READY.json')['signed_sha']==sha(signed) and not (D/'ABORT.jsonl').exists()
  assert sha(signed)==read(probe_dir/'COVERAGE.json')['signed_sha']
  with (D/'series.pid').open('x') as f:f.write(str(os.getpid()))
  for i,(case,end) in enumerate(CASES):
   p=D/(f'{i+1:02}_'+case);j=p/'native'
   try:
    verify(identity);ledger(i)
    w=Watch(j)
    bind(p,signed,w)
    j.mkdir()
    save(p/'ADMISSION.json',dict(case=case,ordinal=301+i,freeze=identity,resources=admit(p),end=end,columns=468,threads=1))
    for src in [C/'X_SIGMA.inc',C/old.LIB,C/(case+'.pwl.inc'),C/'X_SIGMA_observations.csv',D/'X_PROTOCOL.md',osdi,model,D/(case+'.cir'),freeze,*D.glob('*.py')]:
     dst=j/('BENCH.cir' if src.suffix=='.cir' else src.name)
     shutil.copyfile(src,dst)
     assert sha(dst)==sha(src)
    (j/'approved.cmd').write_text('*ng_script\nlet op_verified = 0\n')
    test=read(D/'COS_READY.json')['tests'][p.name]
    assert test['bytes']==cos.LIMIT and test['key']==vc.CANDIDATE+'transport.bin'
    journal(p/'PROBE.jsonl',**test)
    journal(p/'PROBE.jsonl',**cos.put('admission.json',freeze.read_bytes()))
    launch(j,w,lock,case,end,i,identity)
    assert read(j/'VERIFIED.json')['freeze']==identity
   except BaseException as ex:
    journal(D/'ABORT.jsonl',case=case,error=type(ex).__name__,reason=str(ex)[:180])
    raise
  save(D/'FINISHED.json',dict(total=303,freeze=identity))
if __name__=='__main__':
 if sys.argv[1:]==['freeze']:seal()
 elif len(sys.argv)==4 and sys.argv[1]=='start':series(Path(sys.argv[3]),sys.argv[2])
 else:raise SystemExit('freeze or start SHA256 signed-file')
