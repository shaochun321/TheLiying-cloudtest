"""Offline summaries. The input mapping can be archive193.ArchiveVectors."""
import numpy as np
from .verify import require

MODES=('both','fork','stone','neither')

def channel(v, name, spec):
    d,_,s,_=spec['terminals_DGSB']
    def voltage(node):
        return 0 if node=='0' else v['v('+node+')']
    typ=spec['TYPE']
    mode=np.where(typ*(voltage(d)-voltage(s))<0,-1,1)
    return typ*mode*v[name]

def integral(t,x,a,b):
    require(t[0]<=a<b<=t[-1],'window outside trace')
    lo,hi=np.searchsorted(t,a,'right'),np.searchsorted(t,b,'left')
    clock=np.r_[a,t[lo:hi],b]
    values=np.r_[np.interp(a,t,x),x[lo:hi],np.interp(b,t,x)]
    return float(np.sum(np.diff(clock)*(values[1:]+values[:-1])*.5))

def history(v,side):
    t=v['time']
    bus=side+'_fork_x_gyro'
    a=v[f'v({bus}_aqb)']<.5*v[f'v({bus}_rail)']
    k=side+'_both'
    h1,h2=[v[f'v(h{i}_{k})'] for i in (1,2)]
    exchange=v[f'i(@r.xtheta_{k}.rreverse_full_hp_r2[i])']
    leak=v[f'i(@r.xtheta_{k}.rreverse_full_hp_rl[i])']
    report=[]
    for i in np.flatnonzero(a[:-1]&~a[1:])+1:
        following=np.flatnonzero(a[i:])
        j=i+following[0] if len(following) else len(t)
        pulses={}
        for site in ('xplus','xminus'):
            p=v[f'v(xy_{site}_p)']>.5*v[f'v(xy_{site}_rail)']
            rising=np.flatnonzero(p[i:j]&~p[i-1:j-1])+i
            pulses[site]=[dict(t_s=float(t[m]),h2_V=float(h2[m]),z_V=float(v['v(z_positive)'][m])) for m in rising]
        report.append(dict(release_s=float(t[i]),h1_V=float(h1[i]),h2_V=float(h2[i]),
            remaining_range_V=[float(h2[i:j].min()),float(h2[i:j].max())],
            exchange_A=float(exchange[i]),leak_A=float(leak[i]),late_p=pulses,
            h2_delta_V=float(h2[j-1]-h2[i]),exchange_range_A=[float(exchange[i:j].min()),float(exchange[i:j].max())],
            qualification='REVIEW_REQUIRED' if any(pulses.values()) else 'UNMEASURED'))
    return report

def loads(v,side):
    out={}
    for mode in MODES:
        k=side+'_'+mode
        out[mode]=v[f'v(load_{k})']-v[f'v(mid_{k})']
    out['I']=out['both']-out['fork']-out['stone']+out['neither']
    return out

def charge(v,side,mode,a,b):
    k=side+'_'+mode
    t=v['time']
    cap=v[f'i(@c.xtheta_{k}.creverse_full_pn_load[i])']
    res=v[f'i(@r.xtheta_{k}.rreverse_full_pn_load[i])']
    return dict(cap_C=integral(t,cap,a,b),res_C=integral(t,res,a,b),
                total_C=integral(t,cap+res,a,b))

def difference(traces):
    # Compare on the union of native clocks over the shared domain only.
    order=('RplusZ','TplusZ','Rp','Tp')
    start=max(traces[k][0][0] for k in order)
    end=min(traces[k][0][-1] for k in order)
    require(start<end,'no shared time')
    t=np.unique(np.concatenate([traces[k][0] for k in order]))
    t=t[(t>=start)&(t<=end)]
    d=np.zeros_like(t)
    for k,sign in zip(order,(1,-1,-1,1)):
        d+=sign*np.interp(t,*traces[k])
    return t,d

def export(v,folder,spec,windows):
    """Export observed clocks without resampling. windows = {label:(start,end)}."""
    import json
    folder.mkdir(exist_ok=False)
    t=v['time']
    require(np.isfinite(t).all() and np.all(np.diff(t)>0),'clock')
    np.save(folder/'time.npy',t)
    report={}
    for side in 'lr':
        signals=loads(v,side)
        for mode,x in signals.items():
            np.save(folder/f'{mode}_{side}.npy',x)
        report[side]={'release':history(v,side),'windows':{}}
        for label,(a,b) in windows.items():
            report[side]['windows'][label]=dict(
                means_V={k:integral(t,x,a,b)/(b-a) for k,x in signals.items()},
                loads={k:charge(v,side,k,a,b) for k in MODES})
    for name,obj in spec.items():
        x=channel(v,name,obj)
        require(np.isfinite(x).all(),name)
        np.save(folder/(name+'.npy'),x)
    (folder/'windows.json').write_text(json.dumps(report,indent=2,allow_nan=False))

def contrasts(folders,side,windows,dest,mode="both"):
    traces={k:(np.load(p/'time.npy',mmap_mode='r'),np.load(p/f'{mode}_{side}.npy',mmap_mode='r')) for k,p in folders.items()}
    t,d=difference(traces)
    np.savez(dest,time_s=t,D_V=d)
    return {label:integral(t,d,a,b)/(b-a) for label,(a,b) in windows.items()}
