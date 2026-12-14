"""One physical triplet driving one signed G0 group. Offline build only."""
import json
from itertools import combinations
from pathlib import Path
import numpy as np
from .bilateral import addresses, project, AXES
from .b1_full import network
from .compose import HERE, Q1, LIB, read_json
from .verify import digest, hierarchy, require

GROUP = 'r_stone_y'
SUM_R = 10000.  # isolation; 50 times the 200 ohm driver
STONE = read_json('cells/stone.json')


def layout(radius=.003):
    require(radius > 0, 'radius')
    table = {}
    for group, old in addresses().items():
        side, family, axis = group.split('_')
        j = 'xyz'.index(axis)
        sign = 1 if side == 'r' else -1
        center = AXES[0]*sign*STONE['sensor_radius_m']
        # Interleave two equilateral triples on each ring, mirror the stations.
        for k in range(3):
            phi = (2*k + int(family == 'fork'))*np.pi/3
            arm = radius*(AXES[(j+1)%3]*np.cos(phi)+AXES[(j+2)%3]*np.sin(phi))
            arm[0] *= sign
            key = group+'_'+str(k)
            entry = dict(group=group, side=side, family=family, axis=axis,
                         position_m=(center+arm).tolist(), center_m=center.tolist(),
                         sensitive=old['sensitive'], index=k)
            if family == 'fork':
                entry['frame'] = old['frame']
            elif group == GROUP:
                entry['pins'] = {p:key+'_'+p for p in ('input','base','sensed','hist','tap','port')}
            table[key] = entry
    return table


def geometry(table):
    p = {k:np.array(a['position_m']) for k,a in table.items()}
    distance,i,j = min((np.linalg.norm(p[i]-p[j]),i,j) for i,j in combinations(p,2))
    require(distance>1e-10 and len(p)==36,'address collision')
    for group in addresses():
        a = [v for v in table.values() if v['group']==group]
        arms = np.array([np.subtract(v['position_m'],v['center_m']) for v in a])
        require(len(a)==3 and np.max(abs(arms.sum(0)))<1e-12 and
                np.max(abs(arms@a[0]['sensitive']))<1e-12,'mounting')
    return dict(nearest=[i,j],min_center_distance_m=distance,
                equal_ball_radius_limit_m=distance/2,package_fit='UNMEASURED')


def build():
    lines = network(.01)[0]
    start = lines.index('.ends g0_sensor')+1
    cards = ['* N=3 right Y; supply three local specific forces in m/s^2',*lines[1:start]]
    stem = 'xy_xplus'
    inst, = [s for s in lines if s.startswith('Xg_'+stem+' ')]
    cards += [inst.replace(stem,'grp'), 
              'Ccenter bridge_center 0 5e-14']
    src = [s for s in lines if s.lower().startswith(tuple(t+stem+'_' for t in 'rbc'))]
    require(len(src)==19,'N=1 transducer changed')
    for k in range(3):
        key = GROUP+'_'+str(k)
        for s in src:
            s = s.replace(stem+'_zero','grp_zero').replace(stem+'_vsrc','grp_vsrc')
            cards.append(s.replace(stem,key).replace('relation_mid','grp_mid'))
        cards.append(f'Rsum{k} {key}_hist grp_hist {SUM_R:g}')
    for pin, reference in (('p', '0'), ('aqb', 'grp_rail')):
        cards += [f'Rmon_{pin} grp_{pin} {reference} 2e6', f'Cmon_{pin} grp_{pin} 0 5e-14']
    top,mos,aliases,instances = hierarchy(cards)
    require(len(instances)==1 and len(mos)==765,'G0 census')
    for k in range(3):
        key = GROUP+'_'+str(k)
        require(top[f'rsum{k}'][:2]==[key+'_hist','grp_hist'] and
                top['r'+key+'_output'][:2]==[key+'_hist_drive',key+'_hist'],'wiring')
    require(instances['xg_grp']['ports']['reverse_front_x_s']=='grp_hist','G0 pin')
    obs = ['grp_'+p for p in ('hist','vsrc','rail','rest','zero','mid','por','thr','p','aqb','p_at','n_at')]
    for k in range(3):
        obs.extend(GROUP+f'_{k}_'+p for p in ('input','displacement','velocity','sensed','base','hist_drive','hist','tap','port'))
    nodes = set(sum(mos.values(),[]))
    for pol in 'pn':
        prefix = 'xg_grp.reverse_front_'+pol+'_'
        for name in [f'e{i}_{s}' for i in range(1,11) for s in ('vm','q')]+['col_q','op_aq','op_aqb','op_p']:
            node = aliases.get(prefix+name,prefix+name)
            require(node in nodes,node)
            if node not in obs: obs.append(node)
    return cards,obs,mos


def emit(out):
    out.mkdir(exist_ok=True,parents=True)
    table=layout()
    geo=geometry(table)
    cards,obs,mos=build()
    (out/'TRIAD.inc').write_text('\n'.join(cards)+'\n')
    (out/LIB).write_bytes((Q1/'models'/LIB).read_bytes())
    sources={}
    for path in sorted((HERE/'inputs').glob('*/WORLD_3D_STATES.npz')):
        case=path.parent.name
        sources[case]=digest(path.read_bytes())
        ref=read_json('frozen.json')['cases'].get('b1-'+case) or json.loads(path.with_name('MOTION_PROVENANCE.json').read_text())
        require(sources[case]==ref['world'],'World')
        with np.load(path) as world:
            values=project(world,table)
            t=world['time_s']
            np.savez_compressed(out/(case+'.npz'),time_s=t,**values)
            if case=='mixed':
                bench=['* Local World replay; external EKV OSDI required','.include "TRIAD.inc"']
                for k in range(3):
                    key=GROUP+'_'+str(k)
                    bench.append(f'Vmotion{k} {key}_input 0 PWL(')
                    bench.extend(f'+ {x:.17g} {y:.17g}' for x,y in zip(t,values[key],strict=True))
                    bench.append('+ )')
                bench+=['.temp 20','.save i(v.xg_grp.vreverse_src)']+['.save v('+s+')' for s in obs]
                bench+=['.end']
                (out/'LOCAL.cir').write_text('\n'.join(bench)+'\n')
    data=dict(addresses=table,geometry=geo,world_sha256=sources,mos=mos,observe=obs,
              g0_sha256=digest(('\n'.join(cards[2:cards.index('.ends g0_sensor')+1])+'\n').encode()))
    (out/'BUILD.json').write_text(json.dumps(data,indent=2))
