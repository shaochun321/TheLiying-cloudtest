from fetch_common import *
import csv
dest=Path(__file__).resolve().parent
with (dest/'crossings.csv').open('w') as fp,(dest/'crossing_samples.csv').open('w') as raw:
 out=csv.writer(fp);wave=csv.writer(raw)
 out.writerow('case n q_low_s q_high_s zero_low_s zero_high_s lag_min_us lag_max_us vm_minus_h_q_mV delta_vm_mV delta_h_mV'.split())
 wave.writerow('case n time_s q_V vm_V h_V vm_minus_h_V'.split())
 for cache,case,dr in [('xy_review','xy','r'),('minus_d298','minus_xy','f')]:
  m=np.concatenate([np.load(f) for f in sorted((Path('/tmp')/cache).glob('*.npy'))],axis=1)
  d=dict(zip(targets,m));t=d['time']
  vm=d['v(vm_'+dr+'_full)'];h=d['v(xs_full.reverse_full_sgw12'+dr+'_h)'];y=d['v(q_'+dr+'_full)'];q=y>=.5*d['v(rail_full)']
  rows=np.flatnonzero(q[1:]&~q[:-1])+1
  rows=rows[(t[rows]>=3)&(t[rows]<=3.13)]
  assert len(rows)==5
  for num,i in enumerate(rows,1):
   k=i+np.flatnonzero(vm[i:]>=h[i:])[0]
   assert k>i and q[k] and vm[i]<h[i]
   out.writerow([case,num,t[i-1],t[i],t[k-1],t[k],(t[k-1]-t[i])*1e6,(t[k]-t[i-1])*1e6,(vm[i]-h[i])*1e3,(vm[k]-vm[i])*1e3,(h[k]-h[i])*1e3])
   for n in range(t.searchsorted(t[i]-5e-6),t.searchsorted(t[i]+6e-6)):
    wave.writerow([case,num,t[n],y[n],vm[n],h[n],vm[n]-h[n]])
