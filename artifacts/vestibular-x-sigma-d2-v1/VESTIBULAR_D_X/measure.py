"""Offline corrected native-grid observables. Qualification remains subject to D_REQUEST 1-6 review."""
import numpy as np
from tools.archive193 import decode_col,save
from audit import modes
from verdict import judge
import tempfile,json,os,shutil
ARMS=['full','open','restored']
P=['r_fork_x_gyro','l_fork_x_gyro']
def names():
 a=['time']
 def add(n):a.append('v('+n+')')
 for p in P:
  for k in ['rail','por','aqb','port','zero','p']:add(p+'_'+k)
  add('xg_'+p+'.reverse_por_ok')
  add('xg_'+p+'.reverse_front_p_col_q')
 for arm in ARMS:
  for k in ['plus','minus','div','rail','mid','por']:add(k+'_'+arm)
  add('xbias_'+arm+'.reverse_por_ok')
  for i in '12':a.append('i(@n.xs_'+arm+'.nreverse_full_spwi'+i+'_cp[id])')
  for d in 'fr':
   suf=d+'_'+arm
   for k in ['vm','q','p','pb','load']:add(k+'_'+suf)
   for k in ['h','op_aqb','ota_tail']:add('xs_'+arm+'.reverse_full_sgw12'+d+'_'+k)
   for k in '24':a.append('i(@n.xs_'+arm+'.nreverse_full_sgw12'+d+'_ota_m'+k+'[id])')
   a.append('i(@n.xload_'+suf+'.nreverse_full_pn_drive_cp[id])')
 return a
class Projection:
 def __init__(self,cols,n):
  self.idx=[cols.index(k) for k in names()]
  assert shutil.disk_usage('/tmp').free>n*8*len(self.idx)+512*2**20
  self.f=tempfile.TemporaryFile(dir='/tmp')
  self.x=np.memmap(self.f,dtype='<f8',mode='w+',shape=(len(self.idx),n))
 def collect(self,rec,frames):
  off=rec['columns'][0][0];n=rec['rows'];k=rec['first_row']
  for i,j in enumerate(self.idx):
   a,b=rec['columns'][j]
   self.x[i,k:k+n]=decode_col(frames[a-off:a-off+b],n)
 def score(self,j,case):
  data=dict(zip(names(),self.x))
  r=measure(data,case)
  r['mode_audit']=modes(data,j/'X_SIGMA_observations.csv')
  save(j/'WINDOWS.json',json.loads(json.dumps(r,default=lambda x:x.item(),allow_nan=False)))
  del self.x
  self.f.close()
def segments(mask):
 e=np.diff(np.r_[False,mask,False].astype(np.int8))
 return list(zip(np.flatnonzero(e==1),np.flatnonzero(e==-1)-1))
def measure(data,case):
 t=data['time']
 def v(k):return data['v('+k+')']
 def inj(k,drain,source,typ=-1):
  # EKV26 Id is the channel magnitude. Positive means injection into drain.
  mode=np.where(typ*(drain-source)<0,-1.,1.)
  return -typ*mode*data['i(@n.'+k+'[id])']
 assert case in ('Rp','Rm','S') and t[0]==0 and abs(t[-1]-2.4)<1e-9 and (np.diff(t)>0).all()
 lo,hi=.1,.2
 rest=slice(*np.searchsorted(t,[lo,hi]))
 lead=int(case=='Rm')
 direction='r' if lead else 'f'
 out={'case':case,'qualification':'X_SIGMA_D2','events':{},'arms':{},'rest_s':[lo,hi]}
 def span(a,b):return slice(np.searchsorted(t,a),np.searchsorted(t,b,side='right'))
 def band(x):return [float(x.min()),float(x.max())] if x.size else None
 def bracket(i):return [t[max(i-1,0)],t[i]] if i<len(t) else None
 def events(k,x,rail,low=False):
  y=x/rail
  if low:y=1-y
  out['events'][k]=[dict(start=bracket(i),end=bracket(b+1),peak_ratio=y[i:b+1].max(),effective=y[i:b+1].max()>=.9,ordered=i>0 and t[i]-t[i-1]<=1e-4) for i,b in segments(y>=.5)]
 def runs(x):return [[t[i],t[b],t[b]-t[i]] for i,b in segments(x)]
 def integral(i,s):
  dt=np.diff(t[s]);a=i[s]
  l=dt@a[:-1];r=dt@a[1:];m=(l+r)/2
  ab=dt@((abs(a[:-1])+abs(a[1:]))/2)
  return dict(left=l,right=r,trapezoid=m,absolute=ab,resolved=len(a)>1 and abs(l-r)/2<=max(1e-11,.01*ab))
 active=[];ok=np.ones(len(t),bool)
 for p in P:
  rail=v(p+'_rail')
  active.append(v(p+'_aqb')<=.1*rail)
  ok&=(v(p+'_por')<.1*rail)&(v('xg_'+p+'.reverse_por_ok')>.9*rail)
  for n in [p+'_aqb',p+'_p','xg_'+p+'.reverse_front_p_col_q']:events(n,v(n),rail,n.endswith('aqb'))
 for a in ARMS:
  ok&=(v('por_'+a)<.1*v('rail_'+a))&(v('xbias_'+a+'.reverse_por_ok')>.9*v('rail_'+a))
 out['por_abnormal']=runs(~ok)
 wins={'rest':rest,'pre':slice(0,rest.stop),'tail':span(2.30,t[-1]),'whole':slice(0,len(t))}
 out['ports_V']={p:band(v(p+'_port')-v(p+'_zero')) for p in P}
 out['station_overlap']=runs(active[0]&active[1])
 def intervals(mask):return [slice(i,b+1) for i,b in segments(mask)]
 for i,s in enumerate(intervals(active[0]&active[1])):wins['overlap'+str(i)]=s
 if case!='S':
  p=P[lead];other=P[1-lead];z=v(p+'_port')-v(p+'_zero')
  start=np.searchsorted(t,.2);above=(t>=.2)&(z>=.001)
  fall=np.r_[False,(z[:-1]>0)&(z[1:]<=0)]&np.maximum.accumulate(above)
  opposing=(v(other+'_aqb')<=.5*v(other+'_rail'))|(v(other+'_p')>=.5*v(other+'_rail'))|(v('xg_'+other+'.reverse_front_p_col_q')>=.5*v(other+'_rail'))
  stops={'port_zero':fall,'opposing':opposing,'por':~ok}
  def idx(mask):
   h=np.flatnonzero(mask[start:]);return start+int(h[0]) if len(h) else len(t)
  ends={k:idx(x) for k,x in stops.items()}
  stop=min(ends.values());s=slice(start,stop)
  wins['first']=s
  out.update(target=direction,first_s=band(t[s]),front_V=band(z[s]),armed_at=bracket(idx(above)),stop_at={k:bracket(i) for k,i in ends.items()},stop_reason=[k for k,i in ends.items() if i==stop<len(t)])
  # A release requires a prior active interval and a return to the high rail.
  released=(v(p+'_aqb')>=.9*v(p+'_rail')) & np.maximum.accumulate((t>=.2)&active[lead])
  off=idx(released);out['first_station_released']=bracket(off)
  second=released & active[1-lead] & (np.arange(len(t))>=stop)
  for i,s in enumerate(intervals(second)):wins['second'+str(i)]=s
 out['windows_s']={k:band(t[s]) for k,s in wins.items()}
 for a in ARMS:
  arm=out['arms'][a]={}
  rail=v('rail_'+a);mid=v('mid_'+a)
  plus=v('plus_'+a);minus=v('minus_'+a);div=v('div_'+a)
  i1,i2=[inj('xs_'+a+'.nreverse_full_spwi'+n+'_cp',node,rail) for n,node in zip('12',(plus,minus))]
  lead=int(case=='Rm')
  w=wins.copy()
  if case!='S':
   active_both=active[0]&active[1]&(np.minimum(i1,i2)>=1e-7)&(abs(i1-i2)<=.1*np.maximum(i1,i2))
   arm['common']=runs(active_both)
   for k,(i,b) in enumerate(segments(active_both)):
    if t[b]-t[i]>=.020:
     start=np.searchsorted(t,t[i]+.010)
     if t[b]-t[start]>=.010:w['stable'+str(k)]=slice(start,b+1)
     w['entry'+str(k)]=slice(max(0,np.searchsorted(t,t[i]-.01)),start)
     w['exit'+str(k)]=span(t[b],t[b]+.01)
  arm['rail_vs_full_peak_V']=abs(rail-v('rail_full')).max()
  arm['input']={}
  for k,s in w.items():
   if not t[s].size:continue
   u=arm['input'][k]=dict(time=band(t[s]),common_V=band((plus[s]+minus[s])/2-mid[s]),I1=band(i1[s]),I2=band(i2[s]),diff_V=band(plus[s]-div[s]),I200=band((plus[s]-div[s])/2e5),I800=None if a=='open' else band((div[s]-minus[s])/8e5),edge_V=[band(x[s]-mid[s]) for x in (plus,minus,div)],cap_C=[c*(x[s][-1]-x[s][0]) for c,x in [(5e-9,plus),(5e-9,minus),(1e-12,div)]])
   if k=='first' or k.startswith('second'):
    lead=int(case=='Rm') ^ int(k.startswith('second'))
    sign=1-2*lead
    ix=active[lead][s]&(v(P[1-lead]+'_aqb')[s]>=.9*v(P[1-lead]+'_rail')[s])&(sign*(i1[s]-i2[s])>=1e-7)
    def durations(m):return [[t[s][l],t[s][r],t[s][r]-t[s][l]] for l,r in segments(m)]
    u['exclusive']=durations(ix)
    if a!='open':u['directed']=durations((sign*(plus[s]-div[s])>=.005)&(sign*(div[s]-minus[s])/8e5>=2e-8))
  for d in 'fr':
   u=d+'_'+a
   base='xs_'+a+'.reverse_full_sgw12'+d+'_'
   for n in ['q_'+u,'p_'+u,'pb_'+u,base+'op_aqb']:events(n,v(n),rail,n.startswith('pb_') or n.endswith('aqb'))
   gate=v('vm_'+u)-v(base+'h')
   out['events']['vm-h_'+u]=[bracket(k+1) for k in np.flatnonzero(np.diff(gate>=0))]
   drive=inj('xload_'+u+'.nreverse_full_pn_drive_cp',v('load_'+u),rail)
   stem='xs_'+a+'.nreverse_full_sgw12'+d+'_ota_m'
   vm=v('vm_'+u)
   ota=inj(stem+'4',vm,rail)+inj(stem+'2',vm,v(base+'ota_tail'),1)
   load=v('load_'+u);L=load-mid;dl=L-np.median(L[rest])
   arm[d]={}
   for k,s in w.items():
    if not t[s].size:continue
    def first(x,limit):
     hit=np.flatnonzero(x[s]>=limit)
     return bracket(s.start+hit[0]) if hit.size else None
    arm[d][k]=dict(vm_h=band(gate[s]),ota_A=band(ota[s]),drive_A=band(drive[s]),drive_on=first(drive,1e-9),L_on=first(dl,1e-4),L_10mV=first(dl,.01),delta_L=band(dl[s]),cap_C=1e-7*dl[s].max(),parasitic_C=5e-14*(load[s][-1]-load[s][0]),Q_R=integral(L/1e5,s),Q_drive=integral(drive,s),Q_ota=integral(ota,s))
 out['verdict']=judge(data,out,wins,P,ARMS)
 return out
