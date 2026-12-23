from fetch import *
import csv
dest=Path(__file__).resolve().parent
files=sorted(Path('/tmp/xy_review').glob('*.npy'))
assert [int(f.stem) for f in files]==list(range(14,14+len(files)))
vals=np.concatenate([np.load(f) for f in files],axis=1)
d=dict(zip(targets,vals))
t=d['time']
assert t[0]<2.9 and t[-1]>3.13 and (np.diff(t)>0).all()
s=(t>=3)&(t<=3.13)
w=read(j.parent/'WINDOWS.json')
assert sha(j.parent/'WINDOWS.json')==read(j.parent/'VERIFIED.json')['windows_sha']
def v(k):return d['v('+k+')']
def bracket(x):
 z=np.flatnonzero(s&x)
 if len(z):return t[z[0]-1:z[0]+1].tolist()
def stats(x):return [float(x[s].min()),float(x[s].max())]
def q(x):
 dt=np.diff(t[s]);a=x[s]
 return float(dt@((a[1:]+a[:-1])/2))
out=dict(raw_blocks=[14,int(files[-1].stem)],rows=int(s.sum()),arms={})
for a in measure.ARMS:
 arm=out['arms'][a]={}
 rail=v('rail_'+a)
 def channel(k,drain,source,type_):
  x=d['i(@n.'+k+'[id])']
  delta=type_*(drain-source)
  arm.setdefault('min_type_vds',{})[k]=float(delta[s].min())
  return -type_*np.where(delta<0,-1.,1.)*x
 plus,minus,div=[v(z+'_'+a) for z in ('plus','minus','div')]
 r,l=[channel('xs_'+a+'.nreverse_full_spwi'+n+'_cp',x,rail,-1) for n,x in zip('12',(plus,minus))]
 m=s&(v('xy_xminus_aqb')<=.1*v('xy_xminus_rail'))&(v('xy_xplus_aqb')>=.9*v('xy_xplus_rail'))&(l-r>=1e-7)
 arm['exclusive']=[[float(t[i]),float(t[b]),float(t[b]-t[i])] for i,b in measure.segments(m)]
 arm['left_A']=stats(l);arm['right_A']=stats(r)
 arm['edge_Q_C']=q(l-(minus-v('mid_'+a))/1e6+((div-minus)/8e5 if a!='open' else 0))
 arm['edge_cap_C']=float(5e-9*np.diff(minus[s][[0,-1]])[0])
 for direction in 'rf':
  suffix=direction+'_'+a
  load=v('load_'+suffix)
  drive=channel('xload_'+suffix+'.nreverse_full_pn_drive_cp',load,rail,-1)
  vm=v('vm_'+suffix)
  core='xs_'+a+'.nreverse_full_sgw12'+direction+'_'
  ota=channel(core+'ota_m4',vm,rail,-1)+channel(core+'ota_m2',vm,v(core.replace('.nreverse','.reverse')+'ota_tail'),1)
  delta=vm-v(core.replace('.nreverse','.reverse')+'h')
  events={n:[x['start'] for x in w['events'][n+'_'+suffix] if x['effective'] and 3<=x['start'][1]<=3.13] for n in ('q','p','pb')}
  arm[direction]=dict(ota_A=stats(ota),drive_A=stats(drive),drive_Q_C=q(drive),drive_on=bracket(drive>=1e-9),vm_h_nonnegative=bracket(delta>=0),events=events)
  if events['q']:arm[direction]['vm_h_at_q']=float(delta[np.searchsorted(t,events['q'][0][1])])
  if a=='full' and direction=='r':
   with (dest/'first_edges.csv').open('w') as f:
    writer=csv.writer(f);writer.writerow(['s','left_in_A','right_in_A','plus_div_V','I800_A','OTA_in_A','vm_h_V','q_V','p_V','pb_V','drive_in_A','load_mid_V'])
    mask=s&(t>3.02046)&(t<3.02056)
    writer.writerows(zip(*(x[mask] for x in (t,l,r,plus-div,(div-minus)/8e5,ota,delta,v('q_'+suffix),v('p_'+suffix),v('pb_'+suffix),drive,load-v('mid_'+a)))))
save(dest/'first_review.json',out)
print(out['raw_blocks'],out['rows'],out['arms']['full'])
print([min(x['min_type_vds'].values()) for x in out['arms'].values()])

