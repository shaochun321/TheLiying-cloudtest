from pathlib import Path
import json,hashlib
dest=Path(__file__).resolve().parent
D=dest.parent/'VESTIBULAR_D'
def read(f):return json.loads(f.read_bytes())
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
def records(p):return list(map(json.loads,(p/'archive/BLOCKS.jsonl').read_text().splitlines()))
r={}
for name,report,d in [('01_xy','VESTIBULAR_D_XY_REVIEW','r'),('02_minus_xy_R1','VESTIBULAR_D_MINUS_REVIEW','f')]:
 j=D/name/'native'
 w=read(j/'WINDOWS.json');v=read(j/'VERIFIED.json')
 z=read(D.parent/report/'first_review.json')
 assert sha(j/'WINDOWS.json')==v['windows_sha']
 if d=='f':
  before=records(D/'02_minus_xy/native')
  cur=records(j)
  assert len(before)==286 and before==cur[:286]
  assert z['block_sha']==[b['raw_payload_sha256'] for b in cur[:96]]
 out=r[name]={'raw':v['raw'],'blocks':v['blocks'],'freeze':v['freeze'],'first':w['first_s'],'overlap':w['station_overlap'],'por':w['por_abnormal'],'events':{k:e for k,e in w['events'].items() if not k.startswith('vm-h')}}
 for a,arm in w['arms'].items():
  row=out[a]={'corrected_first':z['arms'][a]}
  for dr in 'fr':
   m=z['arms'][a][dr]
   for k in ['q','p','pb']:
    assert m['events'][k]==[e['start'] for e in w['events'][k+'_'+dr+'_'+a] if e['effective'] and 3<=e['start'][1]<=3.13]
   if 'delta_L' in m:assert arm[dr]['first']['delta_L']==m['delta_L']
   row[dr]={win:{k:s[k] for k in ['delta_L','L_10mV','Q_R','cap_C','parasitic_C','vm_h']} for win,s in arm[dr].items()}
   if a=='full':print(name,dr,len(m['events']['q']),len(m['events']['p']),m['vm_h_nonnegative'],m.get('vm_h_at_q'),m['drive_on'],arm[dr]['first']['L_10mV'],m['drive_Q_C'],arm[dr]['first']['parasitic_C'])
  print(name,a,arm['rail_vs_full_peak_V'],arm['input']['first'].get('directed'))
(dest/'mirror.json').write_text(json.dumps(r,indent=2))
