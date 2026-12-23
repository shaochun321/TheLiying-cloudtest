from z_fetch import *
import measure as legacy,csv
from audit import modes
from compact_cache import get
R=here/'replay';A=O/'VESTIBULAR_D_ANALYSIS'
def plain(x):return json.loads(json.dumps(x,default=lambda a:a.item(),allow_nan=False))
def same(x,y):
 if type(x)==dict:
  assert x.keys()==y.keys()
  for k in x:same(x[k],y[k])
 elif type(x)==list:
  assert len(x)==len(y)
  for l,r in zip(x,y):same(l,r)
 elif type(x)==float:assert np.isclose(x,y,rtol=1e-12,atol=1e-25),(x,y)
 else:assert x==y,(x,y)
def one(num):
 folder,case,n,end={297:('01_xy','xy',660137,3.75),299:('02_minus_xy_R1','minus_xy',659731,3.75),300:('03_TplusZ_R1','TplusZ',757895,2.4)}[num]
 j=D/folder/'native';a=j/'archive'
 ref=read(j/'VERIFIED.json');orig=read(j/'WINDOWS.json')
 assert sha(j/'WINDOWS.json')==ref['windows_sha'] and read(j.parent/'STARTS.jsonl')['total']==num
 assert ref['raw']==read(a/'RAW_IDENTITY.json') and ref['raw']['complete_records']==n and ref['raw']['final_archive_roundtrip_verified']
 cols=read(a/'FORMAT.json')['names']
 names=fixed.names()
 if num==300:
  root=Path('/tmp/zsig300')
  names=legacy.names()+[k for k in cols if k.endswith('_ota_tail)')]
 else:
  root=Path('/tmp/zx_d45_replay')/folder
  rows=read(R/(folder+'.blocks.json'))
 assert len(names)==len(set(names))==110 and set(names)==set(fixed.names())
 x=np.empty((110,n));seen=0;hashes=[]
 records=[json.loads(l) for l in (a/'COS.jsonl').read_text().splitlines()]
 blocks=[json.loads(l) for l in (a/'BLOCKS.jsonl').read_text().splitlines()]
 assert len(records)==len(blocks)==ref['blocks']
 for i,b in enumerate(blocks):
  file=root/f'{i:04}.npy'
  blob=get(file);h=digest(blob);hashes.append(h)
  if num!=300:
   assert rows[i]['projection_sha256']==h and rows[i]['raw']==b['raw_payload_sha256'] and rows[i]['object']==records[i]['sha256']
  assert b['first_row']==seen and b['roundtrip_sha256']==b['raw_payload_sha256']
  x[:,seen:seen+b['rows']]=np.load(io.BytesIO(blob));seen+=b['rows']
 assert seen==n and np.isfinite(x).all()
 data=dict(zip(names,x));t=data['time']
 assert t[0]==0 and abs(t[-1]-end)<1e-9 and np.all(np.diff(t)>0)
 assert np.array_equal(t[1:],np.fromfile(j/'accepted_order.bin',dtype='d,d,u1')['f0'])
 audit=modes(data,C/'Z_SIGMA_observations.csv')
 w=plain(fixed.measure(data,case))
 assert w['events']==orig['events'] and not w['por_abnormal']
 mapped=data.copy()
 def v(k):return data['v('+k+')']
 for k,b in audit.items():
  typ=b['TYPE'];dv=typ*(v(b['D'])-v(b['S']))
  mapped[k]=np.where(dv<0,-typ,typ)*data[k]
 check=plain(legacy.measure(mapped,case))
 same(w['arms'],check['arms'])
 if num==300:
  alt=read(A/'TplusZ_corrected.json')
  same(w['arms'],alt['arms'])
  for key,b in audit.items():same([b['min_V'],b['reverse']],alt['sign_audit_min_type_vds_V_reverse_rows'][key])
 else:
  alt=read(A/'mirror.json')[folder]
  assert w['first_s']==[3,3.13]
  for arm in fixed.ARMS:
   expected=alt[arm]['corrected_first']
   same(w['arms'][arm]['input']['first']['exclusive'],expected['exclusive'])
   for dr in 'fr':
    for k in ('drive_A','ota_A','drive_on'):same(w['arms'][arm][dr]['first'][k],expected[dr][k])
    for k in ('q','p','pb'):
     assert [e['start'] for e in w['events'][k+'_'+dr+'_'+arm] if e['effective'] and 3<=e['start'][1]<=3.13]==expected[dr]['events'][k]
 save(R/f'{num}.corrected.json',w)
 srcs=(j/(case+'.pwl.inc')).read_text().split('PWL(')[1:]
 pwl=[np.fromstring(s.split(')')[0].replace('\n+',' '),sep=' ').reshape(-1,2).T for s in srcs]
 assert len(pwl)==6
 def mech(times):
  va=[np.interp(times,*s) for s in pwl]
  return np.mean(va[:3],axis=0)-np.mean(va[3:],axis=0)
 times=np.unique(np.concatenate([s[0] for s in pwl]));delta=mech(times)
 zero=[[times[l],times[r]] for l,r in fixed.segments(delta==0) if r>l]
 edges={}
 for key in [p+'_aqb' for p in fixed.P]+['xs_full.reverse_full_sgw12'+d+'_op_aqb' for d in 'fr']:
  edges[key]=[e['end'] for e in w['events'][key] if e['effective']]
 marks=[]
 if num!=300:
  for row in csv.DictReader((A/'history.csv').open()):
   if row['case']==case:
    idx=int(row['row']);assert t[idx]==float(row['time_s']) and blocks[idx//1536]['raw_payload_sha256']==row['raw_sha256']
    marks.append((idx,'history_'+row['event']))
 for l,r in zero:
  for val in (l,r):marks.append((min(n-1,t.searchsorted(val)),'PWL_zero_boundary'))
 for key,ev in w['events'].items():
  if key.endswith('_full') and key.startswith(('q_','p_')) or key.endswith('aqb') and ('_full.' in key or key.startswith('xy_')):
   for e in ev:
    if not e['effective']:continue
    for k in ('start','end'):
     if e[k]:marks.append((t.searchsorted(e[k][1]),key+'_'+k))
 L={}
 for dr in 'fr':
  l=v('load_'+dr+'_full')-v('mid_full');L[dr]=l-np.median(l[slice(*t.searchsorted(w['rest_s']))])
  for i,b in fixed.segments(L[dr]>=.010):marks.append((i,dr+'_10mV'))
  for i,b in fixed.segments(abs(L[dr])>=.001):
   if b+1<n:marks.append((b+1,dr+'_load_below_1mV'))
 with (R/f'{num}.alignment.csv').open('w') as f:
  wr=csv.writer(f);wr.writerow('event row t_s PWL_RminusL_m_s2 R_hist_zero_V L_hist_zero_V R_aqb_V L_aqb_V plus_div_V f_q_V f_p_V f_aqb_V f_deltaL_V r_q_V r_p_V r_aqb_V r_deltaL_V key raw_sha256'.split())
  for i,key in sorted(marks):
   wr.writerow([key,i,t[i],mech(t[i]),*[v(p+'_hist')[i]-v(p+'_zero')[i] for p in fixed.P],*[v(p+'_aqb')[i] for p in fixed.P],v('plus_full')[i]-v('div_full')[i],*[item for dr in 'fr' for item in (v('q_'+dr+'_full')[i],v('p_'+dr+'_full')[i],v('xs_full.reverse_full_sgw12'+dr+'_op_aqb')[i],L[dr][i])],records[i//1536]['key'],blocks[i//1536]['raw_payload_sha256']])
 summary=dict(ordinal=num,case=case,n=n,columns=628,projection=110,source='previously verified local 494 projections' if num==300 else 'COS GET, object/index/628-column payload match',blocks=len(blocks),raw=ref['raw']['reconstructed_raw_sha256'],source_freeze=ref['freeze'],original_windows=ref['windows_sha'],corrected_windows=sha(R/f'{num}.corrected.json'),scorer=sha(here/'measure_corrected.py'),projection_hashes=hashes,time_order_exact=True,events_preserved=True,adapted_legacy_match=True,reference='TplusZ_corrected whole' if num==300 else 'mirror corrected_first',zero_PWL_s=zero,release_half_rail=edges,sensor_absolute_recovery='UNMEASURED',modes=audit,reversed_samples=sum(z['reverse'] for z in audit.values()),status='PASS')
 save(R/f'{num}.json',plain(summary));print(num,n,summary['reversed_samples'],zero[:5],edges,flush=True)
if __name__=='__main__':
 for k in sys.argv[1:]:one(int(k))
