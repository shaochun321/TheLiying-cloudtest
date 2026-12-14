"""Three independent carrier-resolved rate pickups per signed X station."""
import ctypes as ct
import json
from pathlib import Path
import numpy as np
from .bilateral import fork_input
from .triad import layout
from .fork_params import reference_geometry, Geometry, OUTPUT_COLUMNS, reduce_boundary
from .compose import G0_PINS, cell, rows, LIB, Q1
from .verify import hierarchy, require, digest

def mechanics(source, out, tags=('S','Rp','Rm'), world_dir=None, unique_translation=False):
    out.mkdir(parents=True,exist_ok=False)
    model = ct.CDLL(str((source/'fork.so').resolve()))
    array = np.ctypeslib.ndpointer(dtype=np.float64,flags='C_CONTIGUOUS')
    model.simulate_fork_3d.argtypes=[ct.POINTER(Geometry),array,ct.c_size_t,ct.c_size_t,ct.c_size_t,array]
    model.export_audit.argtypes=[array]
    geom, physical = reference_geometry()
    table = {k:a for k,a in layout().items() if a['group'].endswith('fork_x')}
    identity = {p.name:digest(p.read_bytes()) for p in [source/'fork.so',source/'observed.c',source/'mems_tuning_fork.c']}
    (out/'MOUNTS.json').write_text(json.dumps(dict(table=table,physical=physical,columns=OUTPUT_COLUMNS,source=identity),indent=2))
    for tag in tags:
        path = (world_dir or source)/(tag+'_world.npz')
        with np.load(path) as world:
            t = world['time_s']
            hz = geom.carrier/(2*np.pi)
            cycles = round(t[-1]*hz)
            clock = np.arange(cycles+1)/hz
            require(abs(clock[-1]-t[-1])<1e-12,'carrier endpoint')
            for key,a in table.items():
                motion = fork_input(world,a['position_m'],a['frame'])
                if unique_translation and a['index']:
                    first=table[a['group']+'_0']
                    require(np.array_equal(motion,fork_input(world,first['position_m'],first['frame'])),'distinct motion')
                    continue
                for steps in (64,128):
                    name = f'{tag}_{key}_{steps}'
                    with (out/'STARTS.log').open('a') as f:
                        print(name,file=f)
                    data = np.zeros((cycles+1,len(OUTPUT_COLUMNS)))
                    code = model.simulate_fork_3d(ct.byref(geom),motion,len(t),cycles,steps,data)
                    peaks = np.zeros((5,6))
                    invalid = model.export_audit(peaks)
                    np.savez_compressed(out/(name+'.npz'),time_s=clock,values=data,peaks=peaks,
                                        motion=motion,code=code,invalid=invalid,world_sha256=digest(path.read_bytes()))
                    require(code==invalid==0 and np.isfinite(data).all(),'fork integration')


def assemble(source, out):
    out.mkdir(parents=True, exist_ok=False)
    mounts = json.loads((source/'MOUNTS.json').read_text())
    table = {k:a for k,a in layout().items() if a['group'].endswith('fork_x')}
    require(table == mounts['table'] and len(table)==6, 'mounts')
    template = rows('circuits/paired')
    cards = ['* Three independently driven forks per side', f'.include "{LIB}"',
             '.subckt fork_g0 '+G0_PINS, *cell('g0_positive'), '.ends fork_g0']
    observe = []
    for group in sorted({a['group'] for a in table.values()}):
        bus = group+'_gyro'
        cards.append(template[0].replace('@axis@',group).replace('g0_sensor','fork_g0'))
        for key,a in table.items():
            if a['group'] != group:
                continue
            pin = key+'_gyro'
            for line in template[1:4]:
                line = line.replace('@axis@',key)
                for suffix in ('_zero','_vsrc'):
                    line = line.replace(pin+suffix,bus+suffix)
                cards.append(line)
            cards.append(f'Rsum_{key} {pin}_port {bus}_port 10000')
            observe.extend(pin+s for s in ('_demod','_port_drive','_port'))
        cards.extend([f'Rmon_{group} {bus}_aqb {bus}_rail 2meg', f'Cmon_{group} {bus}_aqb 0 50f'])
        observe.extend(bus+s for s in ('_port','_zero','_rail','_p','_aqb','_vsrc'))
        prefix = 'xg_'+bus+'.reverse_front_p_'
        observe.extend(prefix+s for s in ['col_q','op_aq',*[f'e{i}_q' for i in range(1,11)]])
    _,devices,_,instances = hierarchy(cards)
    require(len(devices)==790 and len(instances)==2,'G0 pair')
    (out/LIB).write_bytes((Q1/'models'/LIB).read_bytes())
    inc = out/'FORK_PAIR.inc'
    inc.write_text('\n'.join(cards)+'\n')
    results = dict(mos=len(devices),net_sha256=digest(inc.read_bytes()),cases={},native=False)
    geom,_ = reference_geometry()
    for tag in ('S','Rp','Rm'):
        bench = ['* Fork triads, mechanical replay only', '.include "FORK_PAIR.inc"']
        info = results['cases'][tag] = {}
        traces = {}
        for key in table:
            record = info[key] = {}
            for steps in (64,128):
                path = source/f'{tag}_{key}_{steps}.npz'
                with np.load(path) as data:
                    t,q = data['time_s'],data['values']
                    gap = geom.plate_gap-data['peaks'][:,:2].max()
                    require(data['code']==data['invalid']==0 and gap>0 and np.isfinite(q).all(),'invalid dynamics')
                    y = q[:,0]
                    idx = reduce_boundary(t,y,2e-5)
                    err = abs(y-np.interp(t,t[idx],y[idx])).max()*5e5
                    chord = q[:,-1].max()*5e5
                    require(err<=10 and chord<=50,'representation')
                    record[str(steps)] = dict(sha256=digest(path.read_bytes()),world=str(data['world_sha256']),
                        min_gap_um=gap*1e6,chord_uV=chord,pwl_uV=err,bound_uV=err+chord,
                        nominal_drive_V=[1.9+.5*y.min(),1.9+.5*y.max()],end_rad_s=y[-1],knots=len(idx))
                    if steps==64:
                        coarse,clock = y,t
            require(np.array_equal(clock,t) and record['64']['world']==record['128']['world'],'clock or World')
            record['resolution_max_uV']=abs(y-coarse).max()*5e5
            traces[key]=y
            bench.append(f'V_{key} {key}_gyro_demod 0 PWL(')
            bench.extend(f'+ {t[j]:.17g} {y[j]:.17g}' for j in idx)
            bench.append('+ )')
        require(len({info[k]['128']['world'] for k in table})==1,'World mismatch')
        info['opposition_residual_rad_s']=max(abs(traces['l_fork_x_'+str(i)]+traces['r_fork_x_'+str(i)]).max() for i in range(3))
        bench.extend(['.temp 20', *[f'.save v({n})' for n in observe], '.end'])
        (out/f'{tag}.cir').write_text('\n'.join(bench)+'\n')
    (out/'BUILD.json').write_text(json.dumps(results,indent=2))


def build(source,out):
    from .triad import emit
    freeze=json.loads((Path(__file__).parent/'protocols/triad_freeze.json').read_text())
    out.mkdir(parents=True,exist_ok=False)
    emit(out/'stone')
    for name,value in freeze['sha256'].items():
        require(digest((out/'stone'/name).read_bytes())==value,'frozen '+name)
    assemble(source,out/'fork')
