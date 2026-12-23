"""D2 offline checks and standalone, no-solver storage admission."""
from series import *
from tools.archive193 import Archiver
from tools.joint_archive import Pack
import csv,tempfile
def local():
 check_base(False);ledger(0)
 for case,end in CASES:
  assert (D/(case+'.cir')).read_text()==deck(case,end)
  assert (C/(case+'.pwl.inc')).read_text().count('PWL(')==6
 with (O/'D45_REVIEW/X_static.csv').open(encoding='utf-8-sig') as f:rows=list(csv.DictReader(f))
 cols=gate.spec(C)
 assert [list(cols.values()).count(k) for k in ('time','voltage','current')]==[1,396,71]
 assert [sum(r['mapping']==k for r in rows) for k in ('same','candidate')]==[94,16]
 assert {r['candidate_raw_name'] for r in rows if r['mapping']!='other_observation'}==set(measure.names())
 for r in rows:
  k=r['Z_score_source_if_used']
  if k:assert k.replace('xy_xplus','r_fork_x_gyro').replace('xy_xminus','l_fork_x_gyro').replace('_hist)','_port)')==r['candidate_raw_name']
 with tempfile.TemporaryDirectory(dir=D) as temp:
  j=Path(temp);raw=j/'synthetic.raw';root=j/'archive';fmt=list(cols.items())
  def head(n):
   return (f'Title: local storage only\nFlags: real\nNo. Variables: 468\nNo. Points: {n:12d}\nVariables:\n'+''.join(f'{i} {x} {k}\n' for i,(x,k) in enumerate(fmt))+'Binary:\n').encode()
  assert gate.parse(head(0))==(fmt,0)
  z=np.random.default_rng(301).normal(size=(2048,468));z[:,0]=np.arange(2048)*1e-6
  payload=z.tobytes()
  with raw.open('xb') as f:
   f.write(head(0)+payload);f.flush();os.fsync(f.fileno())
   before=raw.stat().st_blocks*512
   arch=Archiver(raw,root,Pack(j/'pack'))
   assert arch.rows==2048
   arch.append(payload)
   after=raw.stat().st_blocks*512
   assert after<before//10
   f.seek(0);f.write(head(len(z)));f.flush();os.fsync(f.fileno())
  report=arch.finish()
  assert report['reconstructed_raw_sha256']==digest(head(len(z))+payload)
  assert report['header_count_consistent'] and report['final_archive_roundtrip_verified']
  assert report['archive_pack_bytes']+len(json.dumps(arch.blocks[0]))+4<cos.LIMIT
 return dict(passed=True,prior=300,native_starts=0,models_and_prior_freeze=True,header='synthetic only',columns=len(cols),projected=110,op_checks=len(gate.ready(dict.fromkeys(cols,1))),bytes_before=before,bytes_after=after,roundtrip=report,at=time.time())
def coverage(signed):
 keys=(D/'X_SIGMA_ALL_KEYS.txt').read_text().splitlines()
 assert digest((D/'X_SIGMA_ALL_KEYS.txt').read_bytes())=='74e1a3987e7b5c3ae7526565a53c2eaa18e20d7b9a16b837fa0b976bdbc73589'
 obj=vc.read_objects(signed)
 assert set(keys)==set(obj) and len(keys)==len(obj)==4668
 sig=set();end=float('inf')
 for key in keys:
  vc.CANDIDATE=key.rsplit('/',1)[0]+'/'
  for method in ('GET','PUT'):
   url,expiry=vc.VerifiedCOS.validate_link(obj,key,method)
   params=vc.parse_qs(vc.urlsplit(url).query)
   s=params['q-signature'][0]
   assert re.fullmatch('[0-9a-f]{40}',s) and s not in sig
   sig.add(s);end=min(end,expiry)
 assert end>time.time()+36000
 return dict(signed_sha=sha(signed),expires=end,unique_signatures=len(sig),objects=len(obj))
def remote(signed):
 from offline import verify_candidate
 verify_candidate()
 check_base(False);ledger(0)
 assert not (D/'COS_READY.json').exists() and not (D/'ABORT.jsonl').exists()
 info=coverage(signed)
 assert read(D/'LOCAL.json')['passed']
 state=old.resources(D)
 assert state['free']>=1.25*G and state['ram']>=7*G,state
 probe(signed)
 tests={}
 for i,(case,end) in enumerate(CASES):
  folder=f'{i+1:02}_'+case
  vc.CANDIDATE=cos.PREFIX='gpt/thermal-g3/v6/2026-12-14/vestibular-d/x-sigma-v1/'+folder+'/'
  p=D/'pretransfer'/folder;p.mkdir(parents=True,exist_ok=False)
  tests[folder]=Once(p,signed,old.resources).put('transport.bin',os.urandom(cos.LIMIT))
 assert info==coverage(signed)
 info.update(verified=True,tests=tests,resources=admit(probe_dir),probe=sha(probe_dir/'VERIFIED.json'),at=time.time())
 save(D/'COS_READY.json',info)
if __name__=='__main__':
 if sys.argv[1:]==['local']:
  info=local();info['resources']=old.resources(D)
  save(D/'LOCAL.json',info);print(info)
 elif len(sys.argv)==3 and sys.argv[1]=='remote':
  remote(Path(sys.argv[2]))
 else:raise SystemExit('local or remote signed-file')
