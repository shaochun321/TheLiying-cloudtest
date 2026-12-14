"""Frozen history snapshots; static channel approximation, not OP or firing."""
import sys
import json
from pathlib import Path
from importlib import import_module
import numpy as np
from scipy.optimize import brentq
from .triad import emit, STONE, SUM_R, GROUP
from .compose import HOST
from .b1_audit import ledger
from .verify import require

ids=import_module(HOST.name+'.execution.thermal_g3_q1.analysis.ekv26_static').ids


def snapshot(force,base):
    # Solve displacement equilibrium and capacitive pickup. Freeze the 0.48 s
    # history and (POR released) 4 s G0 reference at specified initial values.
    scale=(2*np.pi*STONE['proof_mass_frequency_Hz'])**2*STONE['proof_mass_gap_m']
    x=-np.array(force)/scale
    require(np.max(abs(x))<1,'mechanical contact')
    cp,cm=1/(1-x),1/(1+x)
    sense=-scale*(cp-cm)/(cp+cm)
    drive=.9*np.tanh(.85/.9*(sense-base))
    r=STONE['loaded_output_R_ohm']
    load=STONE['load_ohm']
    g=np.zeros((4,4))
    g[:3,:3]=np.eye(3)*(1/r+1/load+1/SUM_R)
    g[3,:3]=g[:3,3]=-1/SUM_R
    g[3,3]=3/SUM_R+1/2e6
    v=np.linalg.solve(g,np.r_[drive/r,0])
    tap=1.5+.1*(sense.mean()+(sense-sense.mean())*1e5/(1e5+200))
    port=1.9+.9*np.tanh(.85/.09*(tap-tap.mean()))*load/(r+load)
    pins=np.r_[tap,port,v+1.9,drive+1.9,1.5+.1*sense]
    return dict(force=force,base=base,delta_V=v[-1],history_V=list(v[:3]+1.9),
                tap_V=list(tap),port_V=list(port),margin_V=min(pins.min(),3-pins.max()),
                peak_source_A=max(abs(drive-v[:3]))/r,gap_fraction=max(abs(x)),
                kcl_A=max(abs(g@v-np.r_[drive/r,0])),Rth_ohm=np.linalg.inv(g)[3,3])


def check(out):
    emit(out)
    cards=[s.lower().split() for s in (out/'TRIAD.inc').read_text().splitlines()]
    devices=[s for s in cards if s[0].startswith('n')]
    def dims(s):
        return [float(w.split('=')[1]) for w in s[6:8]]
    require(all(.8e-6<=w<=10e-6 and .5e-6<=l<=10e-6 for w,l in map(dims,devices)),'geometry domain')
    # Extract the two differential stages and current reference from the actual cards.
    parts=[s for s in cards if s[0] in ('rreverse_ilim','nreverse_ilimd') or
           (s[0][1:].startswith('reverse_front_x_') and s[0][0] in 'nr'
            and not s[0].endswith(('_ravg','_mpor')))]
    mos={s[0]:s[1:5] for s in parts if s[0][0]=='n'}
    prefix='reverse_front_x_'
    fixed={'0':0.,'reverse_vsrc':3.,'reverse_sensor_zero':1.9}
    unknown=['reverse_ilim_n']+[prefix+k for k in 'anb atl da db tl ya yb za zb'.split()]
    def current(s,v):
        return ids(s[5],*dims(s),*(v[n] for n in s[1:5]),temp_c=20.)
    def solve(delta,rail,direction):
        def voltages(x):
            return {**fixed,**dict(zip(unknown,x)),prefix+'s':1.9+delta,'reverse_vdd':rail}
        def fun(x):
            v=voltages(x)
            bal=dict.fromkeys(v,0.)
            for s in parts:
                d,b=s[1:3]
                if s[0][0]=='n':
                    b=s[3]
                    i=current(s,v)
                else:
                    i=(v[d]-v[b])/float(s[3])
                bal[d]+=i
                bal[b]-=i
            return np.array([bal[k] for k in unknown])*1e6
        # Gate-only coupling lets us solve both source tails by nested KCL.
        # Bracket each drain between its source and supply, including off branches.
        x=np.zeros(len(unknown))
        def balance(j,lo=0.,hi=rail,children=()):
            node=unknown[j]
            connected=[s for s in parts if node in (s[1],s[3] if s[0][0]=='n' else s[2])]
            def residual(z):
                x[j]=z
                for child in children:
                    balance(child,z,rail)
                v=voltages(x)
                total=0.
                for s in connected:
                    i=current(s,v) if s[0][0]=='n' else (v[s[1]]-v[s[2]])/float(s[3])
                    total+=i if s[1]==node else -i
                return total
            if direction < 0:
                lo,hi=hi,lo
            if lo==hi:
                x[j]=lo
                return
            root=brentq(residual,lo,hi,xtol=1e-15)
            residual(root)
        balance(0)
        balance(1)
        balance(2,children=(3,4))
        balance(5,children=(6,7))
        balance(8)
        balance(9)
        v=voltages(x)
        domain=ledger.model_domain({'v('+k+')':val for k,val in v.items()},mos)
        # Reference membrane potential Vdd/3; only the differential injection pair.
        net={}
        for pol in 'pn':
            pair=[s for s in devices if s[0] in ['nreverse_front_'+pol+'_e1_'+k for k in ('ip','in')]]
            require(len(pair)==2,'injection')
            v[pair[0][1]]=rail/3
            net[pol]=-sum(current(s,v) for s in pair)
        return dict(delta_V=delta,rail_V=rail,root=x.tolist(),converged=bool(np.all(np.isfinite(x))),
                    residual_A=max(abs(fun(x)))*1e-6,domain=domain,pair_A=net)
    trials={}
    for name,f in dict(zero=[0]*3,common=[.01]*3,negative=[-.01]*3,one=[.01,0,0],
                       two=[.01,.01,0],opposed=[.01,-.01,0],gravity=[9.80665]*3).items():
        trials[name]=snapshot(f,f if name=='gravity' else [0]*3)
    spans={}
    for path in sorted(out.glob('*.npz')):
        with np.load(path) as a:
            y=np.column_stack([a[GROUP+'_'+str(i)] for i in range(3)])
            spans[path.stem]=[float(y.min()),float(y.max()),float(np.ptp(y,axis=1).max())]
            for i,idx in enumerate([y.mean(1).argmin(),y.mean(1).argmax()]):
                trials[path.stem+str(i)]=snapshot(y[idx].tolist(),y[0].tolist())
    bound=max(abs(t['delta_V']) for t in trials.values())
    samples=np.unique(np.r_[np.linspace(-bound,bound,41),[t['delta_V'] for t in trials.values()],[-.009,-.006,.006,.009]])
    curves=[]
    for rail in (3.,2.99):
        for direction in (1,-1):
            for d in samples[::direction]:
                row=solve(d,rail,direction)
                curves.append(row)
    n=len(samples)
    disagreement=max(np.max(abs(np.array(a['root'])-b['root'])) for j in (0,2*n)
                     for a,b in zip(curves[j:j+n],reversed(curves[j+n:j+2*n])))
    gates=dict(roots=all(r['converged'] and r['residual_A']<1e-12 for r in curves),
               agreement=bool(disagreement<1e-6),domain=all(r['domain']['result']=='PASS' for r in curves),
               margin=all(t['margin_V']>0 and t['kcl_A']<1e-14 for t in trials.values()))
    report=dict(gates=gates,device_dimensions=len(devices),covered_bias_mos=len(mos),root_order=unknown,
                max_bidirectional_V=disagreement,snapshots=trials,world_span=spans,curves=curves)
    (out/'STATIC.json').write_text(json.dumps(report,indent=2,allow_nan=False))
    print(gates,disagreement,max(x['residual_A'] for x in curves),spans)
    print([x for x in curves if x['domain']['result']!='PASS'][:1])


if __name__=='__main__':
    check(Path(sys.argv[1]))
