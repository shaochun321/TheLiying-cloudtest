"""Read-only retrieval for the two full Z mirror runs. No solver or PUT."""
from pathlib import Path
import sys,concurrent.futures as cf
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'VESTIBULAR_D'))
from stream import *
import measure_corrected as fixed
def pull(folder,o,cache):
 j=here.parent/'VESTIBULAR_D'/folder/'native'
 a=j/'archive'
 b,r=[list(map(json.loads,(a/f).read_text().splitlines())) for f in ('BLOCKS.jsonl','COS.jsonl')]
 ident=read(j/'VERIFIED.json')
 assert len(b)==len(r)==ident['blocks']==430
 assert ident['raw']==read(a/'RAW_IDENTITY.json')
 cols=read(a/'FORMAT.json')['names']
 idx=[cols.index(k) for k in fixed.names()]
 vc.CANDIDATE='gpt/thermal-g3/v6/2026-12-14/vestibular-d/z-sigma-v1/'+folder.removesuffix('_R1')+'/'
 d=cache/folder;d.mkdir(exist_ok=True,parents=True)
 def get(i):
  rec=r[i];spec=b[i];key=rec['key']
  assert key==vc.CANDIDATE+f'block-{i+(286 if folder.startswith("02") else 0):06}.bin'
  f=d/f'{i:04}.npy'
  row=d/f'{i:04}.json'
  if row.exists() and f.exists() and sha(f)==read(row)['projection_sha256'] and read(row)['object']==rec['sha256']:return read(row)
  url,_=vc.VerifiedCOS.validate_link(o,key,'GET')
  status,data=vc.send('GET',url,None,90)
  if status!=200:raise RuntimeError((i,status))
  assert digest(data)==rec['sha256'] and len(data)==rec['bytes']
  body=cos.unpack(data,spec);off=spec['columns'][0][0]
  z=np.array([decode_col(body[x-off:x-off+n],spec['rows']) for x,n in spec['columns']])
  assert z.shape==(628,spec['rows']) and digest(z.T.tobytes())==spec['raw_payload_sha256']
  np.save(f,z[idx])
  line=dict(i=i,first=spec['first_row'],rows=spec['rows'],key=key,object=rec['sha256'],raw=spec['raw_payload_sha256'],projection_sha256=sha(f))
  save(row,line)
  return line
 with cf.ThreadPoolExecutor(12) as pool:
  results=[]
  for i,row in enumerate(pool.map(get,range(len(b)))):
   results.append(row)
   if i%50==0 or i==429:print(folder,i,flush=True)
 save(here/'replay'/(folder+'.blocks.json'),results)
if __name__=='__main__':
 o=vc.read_objects(Path(sys.argv[1]))
 for folder in ['01_xy','02_minus_xy_R1']:pull(folder,o,Path(sys.argv[2]))
