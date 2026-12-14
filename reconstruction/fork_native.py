"""One serial, frozen fork qualification and Mixed extension."""
import json, shutil, zipfile, os
from pathlib import Path
import numpy as np
from . import triad_native as native
from .triad import HERE, LIB, layout
from .compose import HOST, OSDI
from .verify import digest, require
from .bilateral import fork_input
from .full_integration import backend_contract, BACKEND

ROOT = Path('/workspace/output')
D = ROOT/'fork_native_296_299'
SOURCE = ROOT/'fork_triad_20261214'
OLD = ROOT/'triad_native_20261214'
FORK = SOURCE/'build/fork'

def fork_deck(tag):
    bench = (FORK/f'{tag}.cir').read_text().splitlines()
    require(bench.pop()=='.end','end')
    proto = (HERE/'protocols/paired.inc').read_text().splitlines()
    bench.append(proto[1])
    gates=[]
    for side in ('r','l'):
        axis=side+'_fork_x'
        bus=axis+'_gyro'
        inst='xg_'+bus
        nodes=[bus+'_'+s for s in ('por','rest','thr','mid')]
        nodes += [inst+'.reverse_'+s for s in ('por_ok','iref_n','front_x_m')]
        nodes += [inst+'.reverse_front_p_'+s for s in ['op_at','op_ad','col_vm',*[f'e{i}_vm' for i in range(1,11)]]]
        bench.extend(f'.save v({node})' for node in nodes)
        bench.append(f'.save i(v.{inst}.vreverse_src)')
        for line in proto:
            if line.startswith('let ready_') and '@axis@_gyro_' in line and 'gyro_cut' not in line:
                gates.append(line.split(' = ')[1].replace('@axis@',axis))
    require(len(gates)==10,'gate count')
    bench.append(next(s for s in proto if s.startswith('.tran ')).replace('@stop@','2.4'))
    bench.extend(proto[proto.index('.control'):proto.index('op')+1])
    bench.extend(f'let ready_{i} = {g}' for i,g in enumerate(gates))
    bench.extend(['let warm_ready = '+' * '.join(f'ready_{i}' for i in range(len(gates))), 'write READY_OP.raw all'])
    bench.extend(proto[proto.index('echo TG3_READY_GATE $&warm_ready'):])
    return '\n'.join(bench)+'\n'

def prepare():
    old=json.loads((OLD/'PREFLIGHT.json').read_text())
    backend=backend_contract()
    backend['env']={k:v for k,v in backend['env'].items() if not k.startswith('TG3_KCL209')}
    require(backend==old['backend'] and os.access(BACKEND/'ngspice',os.X_OK),'backend')
    with zipfile.ZipFile(SOURCE/'TRIAD_FORK_EVIDENCE.zip') as archive:
        for name,h in json.loads(archive.read('MANIFEST.json')).items():
            if name.startswith('build/fork/'):
                require(digest((SOURCE/name).read_bytes())==h,name)
    translations={}
    base=ROOT/'bilateral_x_mechanics_20261213'
    for tag in ('Tp','Tm','TplusZ'):
        with np.load(base/f'{tag}_world.npz') as w:
            for k,a in layout().items():
                if a['group'].endswith('fork_x'):
                    motion=fork_input(w,a['position_m'],a['frame'])
                    require(np.array_equal(w[a['group']],motion),k)
        for side in 'lr':
            with np.load(base/f'{tag}_{side}_128.npz') as q:
                translations[tag+side]=float(abs(q['values'][:,0]).max())
    mixed=OLD/'run-294'
    for k,h in old['jobs'][4]['sha'].items():
        require(digest((mixed/k).read_bytes())==h,k)
    jobs=[]
    for n,tag in enumerate(['S','Rp','Rm','mixed'],296):
        d=D/f'run-{n}'
        d.mkdir(exist_ok=True,parents=True)
        require(not (d/'ngspice.log').exists(),'already started')
        if tag=='mixed':
            deck=(mixed/'BENCH.cir').read_text()
            end='+ 1.3500000000000001 0\n+ )'
            require(deck.count(end)==3,'PWL ends')
            deck=deck.replace(end,end.replace('+ )','+ 3.5 0\n+ )')).replace('.tran 5e-06 1.35 ','.tran 5e-06 3.5 ')
            inc=mixed/'TRIAD.inc'
        else:
            deck=fork_deck(tag)
            inc=FORK/'FORK_PAIR.inc'
        for p in (HOST/'native/models'/OSDI,FORK/LIB,inc):
            shutil.copyfile(p,d/p.name)
        (d/'BENCH.cir').write_text(deck)
        hashes={k:digest((d/k).read_bytes()) for k in (OSDI,LIB,inc.name,'BENCH.cir')}
        for k in (OSDI,LIB):
            require(hashes[k]==old['jobs'][4]['sha'][k],k)
        jobs.append(dict(run=n,case=tag,end=3.5 if n==299 else 2.4,sha=hashes,columns=deck.count('.save ')+1))
    native.save(D/'PREFLIGHT.json',dict(jobs=jobs,backend=backend,prior=286,translation_peak=translations,
                free=[shutil.disk_usage(p).free for p in (D,'/tmp')]))
    print(translations,[j['columns'] for j in jobs])

def assess(d,path,job):
    from .native_archive import load_raw
    raw=load_raw(path)
    t=raw['time']
    require(abs(t[-1]-job['end'])<1e-10 and np.all(np.diff(t)>0),'endpoint')
    require(all(np.isfinite(a).all() for a in raw.values()),'nonfinite')
    if job['case']=='mixed':
        result=native.assess(d,path,job)
        compare_prefix(d,raw)
        return result
    def voltage(node):
        return raw['v('+node+')']
    report={}
    for side in 'rl':
        axis=side+'_fork_x'
        bus=axis+'_gyro'
        rail=voltage(bus+'_rail')
        zero=voltage(bus+'_zero')
        port=voltage(bus+'_port')
        inst='xg_'+bus+'.reverse_front_'
        signals={k:v for k,v in raw.items() if axis in k}
        signals['relative_V']=port-zero
        signals['dynamic_V']=port-voltage(inst+'x_m')
        for i in range(3):
            pin=axis+f'_{i}_gyro_port'
            signals[f'branch_{i}_A']=(voltage(pin)-port)/10000
            signals[f'driver_{i}_A']=(voltage(pin+'_drive')-voltage(pin))/200
        windows={'rest':(0,.2),'first':(.2,.8),'second':(.8,1.4),'recovery':(1.4,2.4),'tail':(2.3,2.4)}
        events={}
        active={}
        for node in [bus+'_p',bus+'_aqb',inst+'p_op_aq',inst+'p_col_q',*[inst+f'p_e{i}_q' for i in range(1,11)]]:
            high=voltage(node)>rail/2
            if node.endswith('_aqb'):
                high=~high
            edges=np.flatnonzero(np.diff(np.r_[False,high,False]))
            events[node]=t[edges[::2]].tolist()
            if node in (bus+'_p',bus+'_aqb',inst+'p_op_aq'):
                active[node]=[[float(t[a]),float(t[min(b,len(t)-1)]),bool(b==len(t))] for a,b in edges.reshape(-1,2)]
        stats={}
        for label,(a,b) in windows.items():
            w=slice(t.searchsorted(a),t.searchsorted(b,side='right' if b==job['end'] else 'left'))
            stats[label]=dict(span={k:[float(x[w].min()),float(x[w].max()),float(x[w][-1])] for k,x in signals.items()},
                              counts={k:sum(a<=u<b for u in times) for k,times in events.items()})
        report[side]=dict(windows=stats,events_s=events,active_s_end_censored=active)
    native.save(d/'ACTIVITY.json',report)
    return dict(rows=len(t),columns=len(raw),end=t[-1],events=sum(len(e) for side in report.values() for e in side['events_s'].values()))

def compare_prefix(d,raw):
    import tempfile,zstandard
    old=OLD/'run-294'
    with tempfile.TemporaryDirectory() as work:
        path=Path(work)/'prior.raw'
        with (old/'accepted.raw.zst').open('rb') as src,path.open('wb') as dst:
            zstandard.ZstdDecompressor().copy_stream(src,dst)
        with path.open('rb') as f:
            require(native.sha(f)==json.loads((old/'RAW_IDENTITY.json').read_text())['raw_sha256'],'prior SHA')
        prior=native.load_raw(path)
        require(raw.keys()==prior.keys(),'column set')
        t=prior['time']
        u=raw['time']
        n=u.searchsorted(t[-1],side='right')
        same={k:x.tobytes()==raw[k][:n].tobytes() for k,x in prior.items()}
        errors={}
        for k,x in prior.items():
            if k=='time':
                continue
            y=raw[k]
            errors[k]=max(float(abs(x-np.interp(t,u,y)).max()),float(abs(y[:n]-np.interp(u[:n],t,x)).max()))
        native.save(d/'PREFIX.json',dict(old_rows=len(t),new_rows=int(n),byte_equal=same,max_interpolated_difference=errors))

if __name__=='__main__':
    native.D=D
    native.run(assess)
