"""Offline B1/Sigma and paired Theta with physical source decks."""
import json
from collections import Counter
import numpy as np
from scipy.signal import lsim
from .joint_motion import OLD,RZ,T,ROOT
from .fork_native import D,FORK,SOURCE,fork_deck,HERE,LIB,OLD as STONE_RUNS
from .fork_params import reference_geometry, reduce_boundary
from .triad import layout,build,GROUP
from .bilateral import project,stone_sources,SIDES
from .b1_full import network
from .compose import cell
from .verify import digest,hierarchy,require

def sha(path):
    return digest(path.read_bytes())

def save(path,data):
    path.write_text(json.dumps(data,indent=2,allow_nan=False)+'\n')

def freeze():
    jobs=json.loads((D/'PREFLIGHT.json').read_text())['jobs']
    require([j['run'] for j in jobs]==list(range(296,300)),'jobs')
    for j in jobs:
        d=D/f"run-{j['run']}"
        for f,h in j['sha'].items():
            require(sha(d/f)==h,f)
        if j['run']<299:
            require(fork_deck(j['case']).encode()==(d/'BENCH.cir').read_bytes(),'fork driver')
        else:
            old=(STONE_RUNS/'run-294/BENCH.cir').read_text()
            new=old.replace('+ 1.3500000000000001 0\n+ )','+ 1.3500000000000001 0\n+ 3.5 0\n+ )').replace('.tran 5e-06 1.35 ','.tran 5e-06 3.5 ')
            require(new.encode()==(d/'BENCH.cir').read_bytes(),'mixed')
    return dict(native_total=290,jobs=jobs,driver_sha256=sha(HERE/'fork_native.py'),
                fork_local='PASS S/Rp/Rm',mixed_spiking_stop='PASS',mixed_hold_release='PASS',
                mixed_internal='PENDING',common_recovery='PENDING',joint='UNTESTED')

def circuit():
    f=json.loads((HERE/'protocols/fork_freeze.json').read_text())
    pair=HERE/'circuits/fork_pair_frozen.inc'
    require(sha(pair)==f['jobs'][0]['sha']['FORK_PAIR.inc'],'fork')
    stone=build()[0]
    require(digest(('\n'.join(stone)+'\n').encode())==f['jobs'][3]['sha']['TRIAD.inc'],'stone')
    base=network(.01)[0]
    i=base.index('.include "ACTUATION.inc"')
    j=next(k for k,line in enumerate(base) if line.startswith('.temp '))
    cards=['* Triad Z/X joint',*base[1:i],*pair.read_text().splitlines()[2:],*cell('theta')]
    # Replace N=1 pickups. Retain the cross-station bridge, reader and B1 gates.
    for line in base[i+1:j]:
        if any(line.lower().startswith(c+'xy_'+site+'_') for _,site in SIDES.values() for c in 'rbc'):
            if not line.split()[0].endswith(('_bridge','_read','_rdout','_rdload','_tap')):
                continue
        cards.append(line)
    branches={}
    for side,(_,site) in SIDES.items():
        bus='xy_'+site
        group=side+'_stone_z'
        for line in stone[stone.index('.ends g0_sensor')+2:]:
            line=line.replace(GROUP,group).replace('grp_',bus+'_').replace('bridge_center',group+'_center')
            name,tail=line.split(' ',1)
            cards.append(name[0]+side+'_'+name[1:]+' '+tail)
        for k in range(3):
            cards.append(f'Rtap_{side}_{k} {group}_{k}_tap {bus}_tap 10000')
        cards.append(f'Rpositive_{side} {bus}_p z_positive 200k')
        for mode in ('both','fork','stone','neither'):
            k=side+'_'+mode
            a=side+'_fork_x_gyro_aqb' if mode in ('both','fork') else 'rail_'+k
            b='z_positive' if mode in ('both','stone') else '0'
            cards.extend([f'Xbias_{k} src_{k} rail_{k} rest_{k} thr_{k} mid_{k} por_{k} iref_{k} irefp_{k} isolated_bias',
              f'Xtheta_{k} {a} {b} rail_{k} h1_{k} h2_{k} tm_{k} trip_{k} tq_{k} load_{k} mid_{k} rest_{k} src_{k} thr_{k} por_{k} iref_{k} theta_core'])
            branches[k]=[a,b]
    cards+=['Rsum_zero z_positive 0 100k','Csum z_positive 0 100n']
    top,mos,aliases,inst=hierarchy(cards)
    require(len(mos)==2878,'device count')
    for side,(_,site) in SIDES.items():
        bus='xy_'+site
        require(mos['n_b1_'+site+'_signal'][1]==bus+'_port','B1')
        require(top['r'+bus+'_bridge'][:2]==[bus+'_tap','bridge_center'],'bridge')
        for k in range(3):
            key=f'{side}_stone_z_{k}'
            require(top[f'r{side}_sum{k}']==[key+'_hist',bus+'_hist','10000'],'hist')
            require(top[f'rtap_{side}_{k}']==[key+'_tap',bus+'_tap','10000'],'tap')
    for k,p in branches.items():
        require([inst['xtheta_'+k]['ports'][x] for x in 'ab']==p,'cuts')
    nodes={n for args in mos.values() for n in args}
    observe={n for n in nodes if '.' not in n}
    for name,args in top.items():
        if name[0] in 'rcbe': observe.update(args[:2])
        if name[0]=='x': observe.update(args[:-1])
    for n in nodes:
        if n.startswith('xtheta_') or (n.startswith('xg_') and n.endswith(('_vm','_q','_aq','_aqb','_at','_ad','_p','_x_m','_por_ok'))):
            observe.add(n)
    observe.update(k+('_input' if a['family']=='stone' else '_gyro_demod')
                   for k,a in layout().items() if a['group'].endswith(('stone_z','fork_x')))
    saves=['.save v('+n+')' for n in sorted(observe-{'0'})]
    saves+=['.save i(v.'+k+'.vreverse_src)' for k in inst if k.startswith('xg_')]
    scopes={"top":Counter()}
    scope="top"
    for line in cards:
        if line.startswith(".subckt"):
            scope=line.split()[1]
            scopes[scope]=Counter()
        elif line.startswith(".ends"):
            scope="top"
        elif line and line[0].lower() in "nrcbev":
            scopes[scope][line[0].lower()]+=1
    census=scopes["top"].copy()
    for obj in inst.values():
        census.update(scopes[obj["cell"]])
    require(census["n"]==len(mos),"census")
    return cards,saves,dict(ekv=len(mos),expanded_excluding_PWL=census,subcircuits=Counter(a['cell'] for a in inst.values()),
                            theta_inputs=branches,bindings=inst,top=top,mos=mos)

def loaded_estimate(t,u):
    # FOH exact state transition of critical proof mass + 480 ms reference.
    w=2*np.pi*1000
    A=np.array([[0,w,0],[-w,-2*w,0],[1/.48,0,-1/.48]])
    x=lsim((A,[[0],[w],[0]],np.eye(3),np.zeros((3,1))),u-u[0],t)[1]+[u[0],0,u[0]]
    displacement=-x[:,0]/157.9136704174297
    require(abs(displacement).max()<1,'plate gap')
    cp,cm=1/(1-displacement),1/(1+displacement)
    sensed=-157.9136704174297*(cp-cm)/(cp+cm)
    return sensed,.9*np.tanh((.85/.9)*(sensed-x[:,2]))

def aggregate(t,forces):
    # rows: samples; columns: 3 identical circuit types, distinct force histories.
    sensed,drive=map(np.column_stack,zip(*(loaded_estimate(t,u) for u in forces)))
    r=1/(1/200+1/2e6)
    source=drive*(r/200)
    eq=(10000+r)/3
    avg=source.mean(axis=1)
    slow=lsim(([1],[(2e6+eq)*2e-6,1]),avg,t)[1]
    group=(2e6*avg+eq*slow)/(2e6+eq)
    hist=(10000*source+r*group[:,None])/(10000+r)
    return group,hist,sensed

def inputs(out):
    table=layout()
    stones={k:dict(a,input_node=k+'_input') for k,a in table.items() if a['family']=='stone'}
    forks={k:a for k,a in table.items() if a['group'].endswith('fork_x')}
    save(out/'MOUNTS.json',{**stones,**forks})
    geom,_=reference_geometry()
    original=json.loads((FORK/'BUILD.json').read_text())['cases']['Rp']
    for src in (SOURCE,RZ,T/'fork'):
        m=json.loads((src/'MOUNTS.json').read_text())
        require(m['table']==forks and m['source']['fork.so']==sha(OLD/'fork.so'),'model')
    records={}
    projected={}
    for tag in ('Rp','Tp','RplusZ','TplusZ'):
        translation=tag.startswith('T')
        world=(T if translation else OLD)/(tag+'_world.npz')
        path=T/'fork' if translation else RZ if tag=='RplusZ' else SOURCE
        with np.load(world) as w:
            t=w['time_s']
            v=project(w,{**stones,**forks})
            projected[tag]=v
            meta=records[tag]=dict(world=sha(world),end_position_m=w['position_m'][-1].tolist(),
                end_velocity_m_s=w['velocity_m_s'][-1].tolist(),fork={})
            if translation:
                meta['min_Fz_N']=float(w['force_world_N'][:,2].min())
                require(meta['min_Fz_N']>0 and not w['torque_body_N_m'].any(),'translation')
        lines=[stone_sources(t,v,{k:a for k,a in stones.items() if a['axis']=='z'})]
        rates={}
        for key,a in forks.items():
            src=a['group']+'_0' if translation else key
            info=meta['fork'][key]={}
            for steps in (64,128):
                p=path/f'{tag}_{src}_{steps}.npz'
                if tag=='Rp':
                    require(sha(p)==original[key][str(steps)]['sha256'],'Rp identity')
                with np.load(p) as q:
                    require(str(q['world_sha256'])==sha(world) and np.array_equal(q['motion'],v[key]),'projection')
                    clock=q['time_s']
                    data=q['values']
                    gap=geom.plate_gap-q['peaks'][:,:2].max()
                    require(q['code']==q['invalid']==0 and gap>0 and np.isfinite(data).all(),'RK')
                    y=data[:,0]
                    idx=reduce_boundary(clock,y,2e-5)
                    err=abs(y-np.interp(clock,clock[idx],y[idx])).max()*5e5
                    chord=data[:,-1].max()*5e5
                    require(err<=10 and chord<=50,'PWL')
                    info[str(steps)]=dict(source=p.name,sha256=sha(p),min_gap_um=gap*1e6,
                        pwl_uV=err,chord_uV=chord,bound_uV=err+chord,peak_rad_s=abs(y).max(),end_rad_s=y[-1])
                    if steps==64:
                        coarse=y
                        t64=clock
            require(np.array_equal(clock,t64),'resolution')
            info['resolution_uV']=abs(y-coarse).max()*5e5
            rates[key]=y
            pin=key+'_gyro_demod'
            lines.append(f'V_{key} {pin} 0 PWL(')
            lines.extend(f'+ {clock[i]:.17g} {y[i]:.17g}' for i in idx)
            lines.append('+ )')
        meta['opposition_rad_s']=max(abs(rates[f'r_fork_x_{i}']+rates[f'l_fork_x_{i}']).max() for i in range(3))
        (out/f'{tag}.inc').write_text('\n'.join(lines)+'\n')
        np.savez_compressed(out/f'{tag}_projections.npz',time_s=t,**v)
    save(out/'MECHANICS.json',records)
    diffs={}
    for r,tr in [('Rp','Tp'),('RplusZ','TplusZ')]:
        case=diffs[r]={}
        for group in sorted({s['group'] for s in stones.values()}):
            a,b=[np.array([projected[tag][group+'_'+str(i)] for i in range(3)]) for tag in (r,tr)]
            mean_err=abs((a-b).mean(0)).max()
            require(mean_err<1e-6,'mean balance')
            row=case[group]=dict(mean_max_m_s2=mean_err,individual_max_m_s2=abs(a-b).max(axis=1).tolist())
            if group.endswith('_z'):
                ga,ha,sa=aggregate(t,a)
                gb,hb,sb=aggregate(t,b)
                row.update(estimated_hist_delta_uV=abs(ha-hb).max()*1e6,
                           estimated_grp_delta_uV=abs(ga-gb).max()*1e6,
                           group_R_mV=[ga.min()*1e3,ga.max()*1e3],group_T_mV=[gb.min()*1e3,gb.max()*1e3],
                           max_branch_R_nA=abs(ha-ga[:,None]).max()*1e5,
                           pickup_R_V=[sa.min()*.1,sa.max()*.1])
                np.savez_compressed(out/f'{r}_{group}_estimate.npz',time_s=t,group_R=ga,group_T=gb,hist_R=ha,hist_T=hb)
    save(out/'BALANCE.json',diffs)
    bridge={}
    for tag in projected:
        u=np.column_stack([projected[tag][side+'_stone_z_'+str(i)] for side in 'rl' for i in range(3)])
        emf=np.column_stack([loaded_estimate(t,col)[0]*.1 for col in u.T])
        result=bridge[tag]={}
        for bias in (0.,1e-3):
            tapped=station_bridge(emf+np.array([bias]*3+[0]*3))
            result[str(bias)]=dict(peak_local_port_V=abs(tapped['relative']).max(),
                peak_station_port_V=abs(tapped['station']).max(),
                peak_tap_sum_A=abs(tapped['current']).max(),peak_cross_A=abs(tapped['cross']).max())
            if not bias:
                np.savez_compressed(out/(tag+'_bridge.npz'),time_s=t,**tapped)
    save(out/'BRIDGE.json',bridge)

def station_bridge(emf):
    # Quasistatic pickup subnetwork relative to a shared nominal mid.
    # Nodes 0:6 taps, 6:8 local centres, 8:10 station taps, 10 bridge centre.
    G=np.zeros((11,11))
    def link(i,j,r):
        b=np.eye(11)[i]-np.eye(11)[j]
        G[:]+=np.outer(b,b)/r
    for i in range(6):
        G[i,i]+=1/200
        link(i,6+i//3,100000)
        link(i,8+i//3,10000)
    for i in (8,9):
        link(i,10,100000)
    x=emf@np.linalg.solve(G,np.eye(11)[:,:6]/200).T
    def read(v):
        return .9*np.tanh(9.444444444444443*v)/(1+200/2e6)
    return dict(tap=x[:,:6],centre=x[:,6:8],station_tap=x[:,8:10],bridge=x[:,10],
                relative=read(x[:,:6]-x[:,6:8].repeat(3,axis=1)),
                station=read(x[:,8:10]-x[:,10:11]),
                current=(x[:,:6]-x[:,8:10].repeat(3,axis=1))/10000,
                cross=(x[:,8:10]-x[:,10:11])/100000)

def emit(out):
    out.mkdir(exist_ok=True,parents=True)
    cards,saves,meta=circuit()
    (out/LIB).write_bytes((D/'run-296'/LIB).read_bytes())
    for k,i in meta['bindings'].items():
        if i['cell']=='isolated_bias':
            saves.append(f'.save i(v.{k}.vreverse_src)')
        if i['cell']=='theta_core':
            for n in ('rreverse_full_hp_rr','rreverse_full_hp_r2','rreverse_full_hp_rl',
                      'rreverse_full_pn_load','creverse_full_pn_load','creverse_full_pn_cm'):
                saves.append(f'.save @{n[0]}.{k}.{n}[i]')
    (out/'JOINT.inc').write_text('\n'.join(cards)+'\n')
    (out/'OBSERVE.inc').write_text('\n'.join(saves)+'\n')
    save(out/'BINDINGS.json',meta)
    for tag in ('Rp','Tp','RplusZ','TplusZ'):
        deck=['* Offline assembly. No analysis directive.', '.include "JOINT.inc"',f'.include "{tag}.inc"',
              '.include "OBSERVE.inc"','.temp 20','.end']
        (out/f'{tag}.cir').write_text('\n'.join(deck)+'\n')

if __name__=='__main__':
    emit(ROOT/'joint_zx')
    inputs(ROOT/"joint_zx")
