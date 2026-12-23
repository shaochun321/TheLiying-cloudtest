from pathlib import Path
import sys,json,time,concurrent.futures as cf
sys.path.insert(0,'output/VESTIBULAR_D')
from stream import *
import measure
j=D/'02_minus_xy/native/archive'
records=list(map(json.loads,(j/'COS.jsonl').read_text().splitlines()))
blocks=list(map(json.loads,(j/'BLOCKS.jsonl').read_text().splitlines()))
cols=read(j/'FORMAT.json')['names']
targets=list(dict.fromkeys(measure.names()+[k for k in cols if k.endswith('_ota_tail)')]))
if __name__=='__main__':
 o=vc.read_objects(Path(sys.argv[1]))
 vc.CANDIDATE='gpt/thermal-g3/v6/2026-12-14/vestibular-d/z-sigma-v1/02_minus_xy/'
 def pull(i):
  f=Path('/tmp/minus_d298')/f'{i:04}.npy'
  r=records[i];b=blocks[i]
  if not f.exists():
   url,_=vc.VerifiedCOS.validate_link(o,r['key'],'GET')
   for k in range(3):
    try:
     status,data=vc.send('GET',url,None,25)
     if status==200:break
    except OSError:pass
    time.sleep(2)
   else:raise RuntimeError(i)
   assert digest(data)==r['sha256']
   body=cos.unpack(data,b)
   start=b['columns'][0][0]
   a=np.array([decode_col(body[off-start:off-start+n],b['rows']) for off,n in b['columns']])
   assert digest(a.T.tobytes())==b['raw_payload_sha256']
   np.save(f,a[[cols.index(x) for x in targets]])
  z=np.load(f,mmap_mode='r')
  return i,z[0,0],z[0,-1]
 with cf.ThreadPoolExecutor(4) as pool:
  for i in range(0,len(blocks),8):
   out=list(pool.map(pull,range(i,i+8)))
   print(out[0],out[-1],flush=True)
   if out[-1][2]>3.13:break
