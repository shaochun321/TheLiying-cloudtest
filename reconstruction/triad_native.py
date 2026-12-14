"""One serial queue. Each native job has its own OP and original accepted rows."""
import difflib, hashlib, json, os, shutil, subprocess, time
from pathlib import Path
import numpy as np
import zstandard as zstd
from .triad import GROUP, layout, project, HERE, LIB, digest, require
from .bilateral import SPATIAL
from .stone_bench import GEOMETRY
from .compose import HOST, OSDI
from .full_integration import BACKEND, backend_contract, registry
from .native_archive import load_raw

D=Path('/workspace/output/triad_native_20261214')
OLD=D.with_name('triad_20261214')
QUEUE=['startup','rest','common','reversal','mixed','roll']
def save(p,obj):
    tmp=p.with_suffix('.tmp')
    tmp.write_text(json.dumps(obj,indent=2,allow_nan=False))
    tmp.replace(p)

def motion(case):
    if case in ('common','mixed','reversal'):
        a=np.load(D/(case+'.npz'))
        return a['time_s'],[a[GROUP+'_'+str(i)] for i in range(3)]
    if case!='roll':
        t=np.array([0.,.01 if case=='startup' else 1.15])
        return t,np.zeros((3,2))
    t=np.linspace(0,1.6,1601)
    body=SPATIAL.RigidBody(**GEOMETRY)
    # Symmetric angular acceleration: start and end at rest. Support follows body Z.
    alpha=16*np.sin(2*np.pi*np.clip((t-.2)/.4,0,1))
    alpha[(t<=.2)|(t>=.6)]=0
    torque=np.outer(alpha*body.inertia[0],[1,0,0])
    dt=np.diff(t)
    w=np.r_[0,np.cumsum(dt*(alpha[:-1]+alpha[1:])/2)]
    angle=np.r_[0,np.cumsum(w[:-1]*dt+dt**2*(2*alpha[:-1]+alpha[1:])/6)]
    force=body.mass_kg*9.80665*np.column_stack((0*t,-np.sin(angle),np.cos(angle)))
    gravity=np.array([0.,0.,-9.80665])
    world=SPATIAL.integrate(body,t,force,torque,gravity)
    world.update(time_s=t,force_world_N=force,torque_body_N_m=torque,gravity=gravity)
    a=project(world,layout())
    y=np.array([a[GROUP+'_'+str(i)] for i in range(3)])
    center=SPATIAL.point_specific_force(world,[.1,0,0],[0,1,0])
    np.savez_compressed(D/'ROLL_WORLD.npz',**world,center_y=center,stone_y=y)
    err=float(max(abs(center)))
    save(D/'ROLL.json',dict(center_abs_max=err,mean_error=float(max(abs(y.mean(0)-center))),peak=np.max(abs(y),axis=1).tolist(),body=GEOMETRY))
    require(err<1e-5 and np.ptp(y,axis=0).max()>.01,'rotation projection')
    return t,y

def prepare():
    old=(OLD/'TRIAD.inc').read_text()
    new=(D/'TRIAD.inc').read_text()
    expected=''.join(s for s in old.splitlines(True) if not s.startswith(('Rmon_p_at','Rmon_n_at','Cmon_p_at','Cmon_n_at')))
    require(new==expected.replace('Rmon_aqb grp_aqb 0 ','Rmon_aqb grp_aqb grp_rail '),'unexpected edit')
    (D/'LOAD.diff').write_text(''.join(difflib.unified_diff(old.splitlines(True),new.splitlines(True))))
    meta=json.loads((D/'BUILD.json').read_text())
    require(meta==json.loads((OLD/'BUILD.json').read_text()),'geometry/G0')
    config=backend_contract()
    config['env']={k:v for k,v in config['env'].items() if not k.startswith('TG3_KCL209')}
    model=HOST/'native/models'/OSDI
    for p in (model,D/LIB):
        require(digest(p.read_bytes())==registry()['full-common']['inputs'][p.name],'model')
    proto=(HERE/'protocols/b1.inc').read_text().splitlines()
    control=proto[proto.index('.control'):]
    gates=[s.replace('xy_xplus_port','grp_hist').replace('xy_xplus','grp') for s in control if s.startswith('let ready_')][:5]
    gates.append('let ready_005 = v(grp_rail)>2.9')
    control=control[:control.index('op')+1]+gates+['let warm_ready = '+' * '.join(f'ready_{i:03}' for i in range(len(gates))),'write READY_OP.raw all']+control[control.index('echo TG3_READY_GATE $&warm_ready'):]
    jobs=[]
    for n,case in enumerate(QUEUE,290):
        t,y=motion(case)
        d=D/f'run-{n}'
        d.mkdir(exist_ok=True)
        for p in (model,D/LIB,D/'TRIAD.inc'):
            shutil.copyfile(p,d/p.name)
        deck=['* TRIAD '+case,'.include "TRIAD.inc"']
        for k,v in enumerate(y):
            deck.append(f'Vmotion{k} {GROUP}_{k}_input 0 PWL(')
            deck.extend(f'+ {x:.17g} {z:.17g}' for x,z in zip(t,v,strict=True))
            deck.append('+ )')
        obs=meta['observe']+['xg_grp.reverse_por_ok','xg_grp.reverse_front_x_m','bridge_center']
        deck+=proto[:2]+['.save i(v.xg_grp.vreverse_src)']+['.save v('+s+')' for s in obs]
        deck+=[next(s for s in proto if s.startswith('.tran ')).replace('@stop@',str(t[-1]))]+control
        (d/'BENCH.cir').write_text('\n'.join(deck)+'\n')
        jobs.append(dict(run=n,case=case,end=t[-1],sha={p.name:digest(p.read_bytes()) for p in d.iterdir() if p.name in (LIB,OSDI,'TRIAD.inc','BENCH.cir')}))
    free=[shutil.disk_usage(p).free for p in (D,'/tmp')]
    save(D/'PREFLIGHT.json',dict(jobs=jobs,backend=config,free=free,mos=len(meta['mos']),prior=280,columns=len(obs)+2))
    return jobs,config

def sha(stream):
    h=hashlib.sha256()
    for chunk in iter(lambda:stream.read(1048576),b''):
        h.update(chunk)
    return h.hexdigest()

def assess(d,path,job):
    v=load_raw(path)
    t=v['time']
    require(abs(t[-1]-job['end'])<1e-10 and np.all(np.diff(t)>0),'endpoint')
    require(all(np.isfinite(a).all() for a in v.values()),'nonfinite')
    def volts(s):
        return v['v('+s+')']
    rail=volts('grp_rail')
    windows={'all':(0,t[-1])}
    if job['case'] not in ('startup','rest'):
        off={'roll':.6,'common':.55,'mixed':.75,'reversal':1.0}[job['case']]
        windows.update(rest=(0,.15),drive=(.2,off),recovery=(off,t[-1]),tail=(t[-1]-.1,t[-1]))
        if job['case']=='reversal':
            windows.update(first=(.2,.5),second=(.6,.95))
    result={}
    for name,(a,b) in windows.items():
        w=slice(t.searchsorted(a),t.searchsorted(b,side='right'))
        def span(x):
            return [float(x[w].min()),float(x[w].max()),float(x[w][-1])]
        def count(x):
            high=x[w]>rail[w]/2
            return int(np.count_nonzero(high[1:] & ~high[:-1]))
        events={k:count(x) for k,x in v.items() if k.endswith(('_q)','_aq)','_aqb)','_p)'))}
        currents=[(volts(GROUP+f'_{k}_hist')-volts('grp_hist'))/10000 for k in range(3)]
        result[name]=dict(events=events,span={k:span(x) for k,x in v.items()},
           branch_A=[span(x) for x in currents],loading_V=[span(volts(GROUP+f'_{k}_hist_drive')-volts(GROUP+f'_{k}_hist')) for k in range(3)])
    save(d/'ACTIVITY.json',result)
    return dict(rows=len(t),columns=len(v),end=t[-1],events=sum(result['all']['events'].values()))

def run(analysis=assess):
    config=json.loads((D/'PREFLIGHT.json').read_text())
    backend=config['backend']
    env={k:v for k,v in os.environ.items() if not k.startswith('TG3_') and k!='B1_SHADOW_ONLY'}
    env.update(backend['env'])
    results=[]
    for job in config['jobs']:
        n=job['run']
        d=D/f'run-{n}'
        for k,h in job['sha'].items():
            require(digest((d/k).read_bytes())==h,k)
        require(backend_contract()['sha256']==backend['sha256'],'backend')
        scratch=Path('/tmp')/f'triad-native-{n}'
        scratch.mkdir()
        for k in job['sha']:
            shutil.copyfile(d/k,scratch/k)
        path=scratch/'accepted.raw'
        with (d/'ngspice.log').open('xb') as log:
            start=time.time()
            p=subprocess.Popen([str(BACKEND/'ngspice'),*backend['args']],cwd=scratch,env=env,stdout=log,stderr=subprocess.STDOUT)
            record=dict(run=n,pid=p.pid,started=start,total=280+n-289,scratch=str(scratch))
            save(d/'EXECUTION.json',record)
            with (D/'STARTS.jsonl').open('a') as f:
                print(json.dumps(record),file=f)
            print(record,flush=True)
            j=0
            while True:
                try:
                    code=p.wait(timeout=[600,1200,1800,1200,600][j%5])
                    break
                except subprocess.TimeoutExpired:
                    j+=1
                    with (d/'CHECKPOINTS.jsonl').open('a') as f:
                        print(json.dumps(dict(elapsed=time.time()-start,bytes=path.stat().st_size if path.exists() else 0)),file=f)
        record.update(code=code,wall_s=time.time()-start)
        save(d/'EXECUTION.json',record)
        for file in scratch.iterdir():
            if file!=path and file.name not in job['sha']:
                shutil.copyfile(file,d/file.name)
        log=(d/'ngspice.log').read_text(errors='replace')
        require(code==0 and log.count('TG3_READY_TRANSIENT_STARTED')==1 and 'aborted' not in log.lower(),'startup or native error')
        require(load_raw(d/'READY_OP.raw',op=True)['warm_ready'][0]==1,'op')
        result=analysis(d,path,job)
        archive=d/'accepted.raw.zst'
        with path.open('rb') as src,archive.open('xb') as dst:
            zstd.ZstdCompressor(level=4).copy_stream(src,dst)
        with path.open('rb') as src,archive.open('rb') as packed,zstd.ZstdDecompressor().stream_reader(packed) as restored:
            identity=sha(src)
            require(identity==sha(restored),'RAW mismatch')
        result.update(run=n,raw_sha256=identity,bytes=path.stat().st_size,packed=archive.stat().st_size)
        save(d/'RAW_IDENTITY.json',result)
        results.append(result)
        print(result,flush=True)
        if n==290:
            require(result['events']==0,'startup activity')
        path.unlink()
    save(D/'FINAL_RESULT.json',results)

if __name__=='__main__':
    run()
