"""Offline replay of prior projected columns, in the original host workspace."""
import json,sys
from pathlib import Path
import numpy as np
import measure_corrected as fixed
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root/'VESTIBULAR_D'))
import measure as old
review=root/'VESTIBULAR_D_ANALYSIS'
for case,folder,cache,n in [('xy','01_xy','xy_review',80),('minus_xy','02_minus_xy_R1','minus_d298',96),('TplusZ','03_TplusZ_R1','zsig300',494)]:
 files=sorted((Path('/tmp')/cache).glob('*.npy'))
 assert len(files)==n
 columns=json.loads((Path('/workspace/output/VESTIBULAR_D')/folder/'native/archive/FORMAT.json').read_text())['names']
 names=list(dict.fromkeys(old.names()+[k for k in columns if k.endswith('_ota_tail)')]))
 data=dict(zip(names,np.concatenate([np.load(f) for f in files],axis=1)))
 assert set(fixed.names())<=data.keys() and np.all(np.diff(data['time'])>0)
 w=fixed.measure(data,case)
 orig=json.loads((root/'VESTIBULAR_D'/folder/'native/WINDOWS.json').read_text())
 if case=='TplusZ':
  ref=json.loads((review/'TplusZ_corrected.json').read_text())
  assert w['arms']==ref['arms'] and w['events']==orig['events']
  print(case,len(data['time']),w['arms']['full']['common'])
 else:
  assert w['first_s']==[3,3.13]
  for a,r in w['arms'].items():
   expected=json.loads((review/'mirror.json').read_text())[folder][a]['corrected_first']
   assert r['input']['first']['exclusive']==expected['exclusive']
   for d in 'rf':
    x=r[d]['first']
    assert x['delta_L']==orig['arms'][a][d]['first']['delta_L']
    for k in ['drive_A','ota_A','drive_on']:assert x[k]==expected[d][k]
    for k in ['q','p','pb']:
     assert [e['start'] for e in w['events'][k+'_'+d+'_'+a] if e['effective'] and 3<=e['start'][1]<=3.13]==expected[d]['events'][k]
  print(case,w['first_s'],w['arms']['full']['input']['first']['exclusive'])
 del data
