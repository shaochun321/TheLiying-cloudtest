from fetch_common import *
dest=Path(__file__).resolve().parent
files=sorted(Path('/tmp/zsig300').glob('*.npy'))
assert len(files)==494 and all(i==int(f.stem) for i,f in enumerate(files))
arr=np.concatenate([np.load(f,mmap_mode='r') for f in files],axis=1)
d=dict(zip(targets,arr))
t=d['time']
assert len(t)==757895 and t[0]==0 and abs(t[-1]-2.4)<1e-9 and np.all(np.diff(t)>0) and np.isfinite(arr).all()
def v(x):return d['v('+x+')']
mapped=d.copy()
check={}
def adapt(k,drain,source,typ):
 key='i(@n.'+k+'[id])'
 dv=typ*(drain-source)
 check[key]=[float(dv.min()),int((dv<0).sum())]
 # Frozen measure.inj returns -x. Supply it with signed drain current.
 mapped[key]=typ*np.where(dv<0,-1.,1.)*d[key]
for a in measure.ARMS:
 rail=v('rail_'+a)
 for i,n in enumerate(['plus','minus'],1):
  adapt(f'xs_{a}.nreverse_full_spwi{i}_cp',v(n+'_'+a),rail,-1)
 for dr in 'fr':
  u=dr+'_'+a
  b=f'xs_{a}.nreverse_full_sgw12{dr}_ota_'
  adapt(b+'m4',v('vm_'+u),rail,-1)
  adapt(b+'m2',v('vm_'+u),v(b.replace('.nreverse','.reverse')+'tail'),1)
  adapt(f'xload_{u}.nreverse_full_pn_drive_cp',v('load_'+u),rail,-1)
w=measure.measure(mapped,'TplusZ')
w['sign_audit_min_type_vds_V_reverse_rows']=check
w['note']='Derived offline. Only injection convention adapted using measured D/S and EKV TYPE and Mode. No changes to thresholds.'
for a,ar in w['arms'].items():
 print(a,ar['common'][:10],ar['input']['whole']['diff_V'])
 for dr in 'fr':
  print(dr,ar[dr]['whole']['delta_L'],ar[dr]['whole']['vm_h'],ar[dr]['tail']['delta_L'])
 for k,r in ar['input'].items():
  if k.startswith('stable') or k=='tail':print(k,r['time'],r['diff_V'],r['I1'],r['I2'],r['edge_V'][:2])
print('events',[(k,len(e)) for k,e in w['events'].items() if e],w['station_overlap'],w['por_abnormal'])
save(dest/'TplusZ_corrected.json',json.loads(json.dumps(w,default=lambda x:x.item(),allow_nan=False)))
