from pathlib import Path
import os,json,sys,time,hashlib,tarfile,io
import numpy as np
D=Path(__file__).resolve().parent
O=D.parent
W=O.parent
C=O/'VESTIBULAR_C'
K=D/'keys'
KIT=O/'ZX_303_KIT'
sys.path[:0]=[str(W/'TheLiying-cloudtest'),str(KIT),str(O/'ZX_NEXT')]
import resume as old,archive_cos as cos, verified_cos as vc
from tools.archive193 import save,header,digest,decode_col
from tools.joint_supervisor import journal
read=old.read
if not __debug__:raise RuntimeError('requires assertions')
def sha(p):
 with p.open('rb') as f:
  h=hashlib.sha256()
  while b:=f.read(1048576):h.update(b)
 return h.hexdigest()
class Once(vc.VerifiedCOS):
 def verify(self,rec,expected=None,**kw):
  code,b=self.attempt('GET',rec['key'],1,time.monotonic()+120)
  if code!=200 or len(b)!=rec['bytes'] or digest(b)!=rec['sha256'] or (expected is not None and b!=expected):
   raise vc.TransportStop('single GET/identity failure '+str(code))
  self.log(key=rec['key'],verified=True,bytes=len(b),sha256=digest(b))
  return b
 def put(self,name,data):
  assert 0<len(data)<=vc.LIMIT and not self.read_only
  k=vc.CANDIDATE+name
  self.link(k,'GET');self.link(k,'PUT')
  p=self.pending/name
  with p.open('xb') as f:f.write(data);f.flush();os.fsync(f.fileno())
  fd=os.open(self.pending,os.O_DIRECTORY)
  try:os.fsync(fd)
  finally:os.close(fd)
  rec=dict(key=k,bytes=len(data),sha256=digest(data))
  self.log(pending=True,**rec)
  code,_=self.attempt('PUT',k,1,time.monotonic()+120,data)
  if code!=200:raise vc.TransportStop('single PUT failure '+str(code))
  self.verify(rec,data)
  p.unlink()
  return rec
def bind(parent,signed,guard):
 keys=(D/'X_SIGMA_ALL_KEYS.txt').read_text().splitlines()
 o=vc.read_objects(signed)
 assert len(keys)==len(o)==4668 and set(keys)==set(o)
 batch=(K/(parent.name+'.txt')).read_text().splitlines()
 prefix='gpt/thermal-g3/v6/2026-12-14/vestibular-d/x-sigma-v1/'+parent.name+'/'
 vc.CANDIDATE=cos.PREFIX=prefix
 assert set(batch)=={k for k in o if k.startswith(prefix)}
 expiry=float('inf')
 for k in batch:
  get,g=vc.VerifiedCOS.validate_link(o,k,'GET')
  put,p=vc.VerifiedCOS.validate_link(o,k,'PUT')
  assert get!=put
  expiry=min(expiry,p,g)
 assert expiry-time.time()>36000
 cos.capacity=sum('/block-' in k for k in batch)
 assert (len(batch),cos.capacity) in [(3,1),(1555,1536)]
 parent.mkdir(mode=0o700)
 save(parent/'COVERAGE.json',dict(keys=len(batch),blocks=cos.capacity,expires=expiry,keys_sha=sha(D/'X_SIGMA_ALL_KEYS.txt'),signed_sha=sha(signed)))
 cos.client=Once(parent,signed,guard)
 for n in ('STARTS','PROBE','transport'):(parent/(n+'.jsonl')).touch()
def publish(job):
 cos.publish(job)
 index=read(job/'REMOTE.jsonl')
 parts=json.loads(cos.fetch(index))
 with tarfile.open(fileobj=io.BytesIO(b''.join(cos.fetch(r) for r in parts)),mode='r:gz') as t:
  for name in ['archive/'+x for x in ('FINAL_HEADER.bin','FORMAT.json','BLOCKS.jsonl','COS.jsonl','RAW_IDENTITY.json')]+['ADMISSION.json','STARTS.jsonl']:
   src=(job/name) if name.startswith('archive') else job.parent/name
   assert digest(t.extractfile(name).read())==sha(src)
 return index
class Checked(cos.Rotate):
 def append(self,block):
  a=np.frombuffer(block,dtype='<f8').reshape(-1,468)
  assert np.isfinite(a).all() and (np.diff(a[:,0])>0).all()
  assert a[0,0]==0 if self.last_time is None else a[0,0]>self.last_time
  super().append(block)
def probe(signed):
 p=D/'00_storage_probe'
 bind(p,signed,old.resources)
 save(p/'ADMISSION.json',dict(synthetic=True,native_starts=0,source=sha(D/'stream.py')))
 j=p/'synthetic';j.mkdir()
 raw=j/'accepted.raw'
 def head(n):
  return (f'Title: synthetic storage probe\nFlags: real\nNo. Variables: 468\nNo. Points: {n:12d}\nVariables:\n0 time time\n'+''.join(f'{i} v(x{i}) voltage\n' for i in range(1,468))+'Binary:\n').encode()
 a=np.random.default_rng(42).standard_normal((2048,468))
 a[:,0]=np.arange(2048)*1e-6
 payload=a.tobytes()
 with raw.open('xb') as f:
  f.write(head(0)+payload);f.flush();os.fsync(f.fileno())
  before=raw.stat().st_blocks*512
  arch=Checked(raw,j/'archive')
  assert arch.rows==2048
  arch.append(payload)
  after=raw.stat().st_blocks*512
  assert after<before//10 and arch.pack.path.stat().st_blocks*512<arch.pack.tell()//10
  f.seek(0);f.write(head(len(a)));f.flush();os.fsync(f.fileno())
 m=arch.finish()
 assert m['header_count_consistent'] and m['reconstructed_raw_sha256']==digest(head(len(a))+payload)
 result=dict(synthetic=True,native_starts=0,before=before,after=after,roundtrip=m['reconstructed_raw_sha256'],index=publish(j),source=sha(D/'stream.py'))
 save(p/'VERIFIED.json',result)
 print(result,flush=True)
if __name__=='__main__':probe(Path(sys.argv[1]))
