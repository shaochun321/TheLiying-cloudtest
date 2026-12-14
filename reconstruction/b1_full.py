"""Dual-site B + recb at the shared G0, common and differential circuit boundary."""
import io
import numpy as np
from .compose import (stone, SITES, rows, definitions, cell, LIB, OSDI, HERE,
                      Q1, HOST, stone_actuation, read_json)
from .rec_bench import make_deck
from .verify import hierarchy, require, digest
from .b1_audit import PLAN, CONTRACT, LIMITS, check_trace, startup, integrated, split_gates, common_kcl, gear_diagnostic, ledger
from .b1_score import rising
from .native_archive import load_raw

CASES={'quiet':(.01,{'rest':(0,.01)}),**{x['case']:(x['stop_s'],x['window']) for x in PLAN['queue']},
       'reversal':(1.6,dict(rest=(.02,.15),before=(.2,.5),transition=(.5,.6),after=(.6,.95),recovery=(1.,1.6)))}

def network(stop):
    # Reuse the two-arm cell generator. Replace passive dummy inputs and
    # their auxiliary sources with both complete, independently powered G0s.
    base,obs=make_deck('rec',stop)
    lines=base.decode().splitlines()
    part=definitions(True)
    cards=['* B1 full dual stone + history G0 and continuous recb',lines[1],*part[:part.index('.ends g0_sensor')+1]]
    for s in lines[2:]:
        if s.startswith('.temp ') or s.startswith('.options '):break
        name=s.split()[0].lower() if s.split() else ''
        for site in SITES:
            stem='xy_'+site
            if name=='v'+stem+'_supply':
                org=list(stone('xy',site,True))
                cards.extend([org[0].replace(stem+'_port ',stem+'_hist '),org[-1]])
                break
            if name in {'b'+stem+'_zero','r'+stem+'_avg','c'+stem+'_avg','c'+stem+'_hist'}:break
        else:cards.append(s)
    cards.extend(rows('circuits/common_load')[1:])
    protocol=rows('protocols/b1')
    extra=sorted(set(obs['expected'])-set(CONTRACT['expected'])-{'v(xy_'+site+'_avg)' for site in SITES})
    for k,line in enumerate(protocol):
        if line.startswith('.tran '):
            names=[a[2:-1] if a.startswith('i(@') else a for a in extra]
            cards.extend('.save '+' '.join(names[i:i+8]) for i in range(0,len(names),8))
        if line.startswith(('let ready_004','let ready_009')):
            line=line.replace('_port)','_hist)')
        if line.startswith('let warm_ready'):
            for idx,site in enumerate(SITES,15):
                cards.append(f'let ready_{idx:03} = abs(v(xy_{site}_hist)-v(xy_{site}_zero)) < 0.001')
            line+=' * ready_015 * ready_016'
        if line.startswith('write READY_OP.raw'):
            line+=' v(xy_xplus_hist) v(xy_xminus_hist) ready_015 ready_016'
        cards.append(line.replace('@stop@',f'{stop:g}'))
    return cards,obs,sorted(set(CONTRACT['expected'])|set(extra))

def inspect_full(lines,obs,expected):
    top,mos,aliases,inst=hierarchy(lines)
    require(len(mos)==len(obs['domain_devices'])+2*sum(x.startswith('n') for x in cell('g0_positive')+cell('g0_negative_extension')),'Device census')
    require(all(mos[k]==terms for k,terms in obs['domain_devices'].items()),'Local MOS binding changed')
    require(all(mos[k]==terms for k,terms in CONTRACT['domain_devices'].items()),'B1 adapter')
    require(all(x in lines for x in rows('circuits/common_load')+cell('b1_exchange')),'Common or exchange wiring')
    for site in SITES:
        a='xy_'+site
        pins=inst['xg_'+a]['ports']
        require(pins['reverse_front_x_s']==a+'_hist' and pins['reverse_sensor_zero']==a+'_zero','G0 input')
        require(top['r'+a+'_output'][:2]==[a+'_hist_drive',a+'_hist'] and top['r'+a+'_rdout'][:2]==[a+'_port_drive',a+'_port'],'Transducer routing')
        require(top['r'+a+'_bridge'][:2]==[a+'_tap','bridge_center'],'Center')
        require(list(stone('xy',site,True))[-1] in lines,'G0 export')
        require(not set(top)&{t+a+suffix for t,suffix in [('v','_supply'),('b','_zero'),('r','_avg'),('c','_avg'),('c','_hist')]},'Duplicate load')
    for s in 'fr':
        require(inst['xload_'+s]['ports']['trigger']=='sigma_'+s+'_recb','Load trigger')
    saved=set(['time'])
    for line in lines:
        if line.startswith('.save '):
            for x in line.lower().split()[1:]:
                if x.startswith('@'):x='i('+x+')'
                if x.startswith('v('):x='v('+aliases.get(x[2:-1],x[2:-1])+')'
                saved.add(x)
    require(set(expected)==saved,'Observation mismatch '+str(set(expected)^saved))
    require(sum(s.startswith('let ready_') for s in lines)==17 and lines.count('run accepted.raw')==1,'Protocol')
    return dict(expected=expected,domain_devices=obs['domain_devices'],bindings=inst,total_mos=len(mos),domain_scope='non-G0 only',columns=len(expected),unavailable=CONTRACT['unavailable_currents'])

def norton_pickups(lines,expected):
    """Preserve tap-to-mid port current. The shunt current alone is not the feed current."""
    from .stone_bench import HARDWARE
    cards=list(lines)
    names=set(expected)
    r=HARDWARE['pickup_output_ohm']
    for site in SITES:
        a='xy_'+site
        emf=f'v({a}_emf)'
        expr=f'v({a}_sensed)*{HARDWARE["pickoff_V_per_m_s2"]}*v({a}_vsrc)/3'
        source=f'B{a}_pickup {a}_emf relation_mid V={{{expr}}}'
        series=f'R{a}_feed {a}_emf {a}_tap {r}'
        require(r>0 and cards.count(source)==cards.count(series)==1,'Pickup source pair')
        cards[cards.index(source)]=f'B{a}_norton relation_mid {a}_tap I={{({expr})/{r}}}'
        cards[cards.index(series)]=f'R{a}_shunt {a}_tap relation_mid {r}'
        old,new=f'@r{a}_feed[i]',f'@r{a}_shunt[i]'
        names.remove(emf)
        names.remove(f'i({old})')
        names.add(f'i({new})')
        for i,line in enumerate(cards):
            if line.startswith('.save '):
                cards[i]=' '.join(new if x==old else x for x in line.split() if x!=emf)
        require(not any(a+'_emf' in x.lower() for x in cards),'Unexpected EMF consumer')
    return cards,sorted(names)

def assemble_full(case,*,norton=False):
    stop,windows=CASES[case]
    lines,obs,expected=network(stop)
    if norton:lines,expected=norton_pickups(lines,expected)
    binding=inspect_full(lines,obs,expected)
    src='common' if case=='quiet' else case
    p=HERE/'inputs'/src/'WORLD_3D_STATES.npz'
    data=p.read_bytes()
    if src!='reversal':require(digest(data)==read_json('frozen.json')['cases']['b1-'+src]['world'],'Motion source')
    with np.load(io.BytesIO(data)) as w:
        act,geo=stone_actuation(w,'xy')
        require(w['time_s'][-1]>=stop-1e-12,'Motion coverage')
    files={'BENCH.cir':('\n'.join(lines)+'\n').encode(),'WORLD_3D_STATES.npz':data,'ACTUATION.inc':act,
        LIB:(Q1/'models'/LIB).read_bytes(),OSDI:(HOST/'native/models'/OSDI).read_bytes()}
    for k,h in read_json('frozen.json')['common_files'].items():
        if k in files:require(digest(files[k])==h,'Model')
    return files,binding,dict(case=case,stop_s=stop,window=windows,geometry=geo,input=src)

def score(folder,raw):
    return score_vectors(folder,load_raw(raw))

def score_vectors(folder,v):
    import json,re
    read=lambda f:json.loads((folder/f).read_bytes())
    spec=read('BUILD.json')
    b=read('STRUCTURAL_PREFLIGHT.json')
    op=load_raw(folder/'READY_OP.raw',op=True)
    t=v['time']
    require(set(v)==set(b['expected']),'Actual RAW columns')
    check_trace(v,spec['stop_s'],spec['window'],b['expected'])
    count=re.findall(r'^Accepted timepoints\s*=\s*(\d+)',(folder/'ngspice.log').read_text(errors='replace'),re.M)
    require(count and int(count[-1])==len(t),'Row count')
    gates=startup(op,v)
    require(all(op[k][0]==1 for k in ('ready_015','ready_016')),'History rest')
    gates.update(passed_gates=len(PLAN['op_gates'])+2,origin_channels=len(PLAN['op_voltages'])+2,origin_max_V=max(abs(float(v[k][0]-op[k][0])) for k in v if k in op))
    limit=LIMITS['minimum_load_response_V']
    V=lambda k:v['v('+k+')']
    checks={}
    for site in SITES:
        a='xy_'+site
        checks[a+'.hist_origin']=abs(V(a+'_hist')[0]-op['v('+a+'_hist)'][0])<=LIMITS['sensor_match_V']
        checks[a+'.pickup']=bool(V(a+'_tap').min()>0 and V(a+'_tap').max()<3)
    for a,z in [('relation','xbias_relation')]+[('xy_'+s,'xg_xy_'+s) for s in SITES]:
        rail=V(a+'_rail')
        checks[a+'.ready']=bool(np.all((rail>2.9)&(V(a+'_por')<rail/2)&(V(z+'.reverse_por_ok')>rail/2)))
    dom=ledger.model_domain(v,b['domain_devices'])
    require(dom['covered']==dom['total'],'Domain coverage')
    # Original score expects G0 input under the historical port name. Only
    # its reported G0_input_range uses it. Keep true port statistics separately.
    view=dict(v)
    for site in SITES:view[f'v(xy_{site}_port)']=V(f'xy_{site}_hist')
    original=integrated(view,spec,folder/'WORLD_3D_STATES.npz')
    verdict=split_gates(original)
    loads={s:abs(V(f'sigma_{s}_load')-V('relation_mid')) for s in 'fr'}
    both=(loads['f']>=limit)&(loads['r']>=limit)
    windows={}
    for name,(l,u) in spec['window'].items():
        m=(t>=l)&(t<u)
        group=original['windows'][name]
        def interval(x):return [float(x[m].min()),float(x[m].max())]
        joint=both&m
        windows[name]=dict(overlap_s=float(np.diff(t)[joint[:-1]&joint[1:]].sum()),
          port_diff_V=interval(V('xy_xplus_port')-V('xy_xplus_zero')-V('xy_xminus_port')+V('xy_xminus_zero')),
          common_V=interval(V('common_load')-V('relation_mid')),adapter_V=interval(V('xs_edge.adapted_p')-V('xs_edge.adapted_m')))
        if spec['case']=='reversal' and name in ('before','after'):
            on,off=('f','r') if name=='before' else ('r','f')
            a,c=group['sigma'][on],group['sigma'][off]
            checks[name+'.arm']=bool(a['events_s'] and a['peak_V']>=limit and not c['events_s'] and c['peak_V']<limit)
        if name=='rest':
            checks['rest.G0_quiet']=all(not x['collector_events_s'] and not any(x['unit_counts']) for x in group['populations'].values())
    if spec['case']=='quiet':
        checks['quiet.entire']=bool(max(abs(V('common_load')-V('relation_mid')))<limit and all(max(loads[s])<limit and np.all(V('sigma_'+s+'_q')<V('relation_rail')/2) for s in 'fr'))
    common=common_kcl(v)
    work={a:float(np.trapezoid(-V(a+'_vsrc')*v['i(v.'+k+'.vreverse_src)'],t)) for a,k in [('relation','xbias_relation')]+[('xy_'+s,'xg_xy_'+s) for s in SITES]}
    return dict(rows=len(t),columns=len(v),last_s=float(t[-1]),startup=gates,extra={k:bool(z) for k,z in checks.items()},
        domain=dom,common=common,original=original,windows=windows,original_charge=verdict['original_charge'],
        function='PASS' if verdict['function']=='PASS' and all(checks.values()) else 'FAIL',
        gear={s:gear_diagnostic(v,s) for s in 'fr'},supply_work_J=work,terminal_ledger='UNMEASURED',full_energy='UNMEASURED')

def export_full(out):
    import json,difflib
    from .verify import prepare
    def write(file,data):file.write_text(json.dumps(data,ensure_ascii=False,indent=2,allow_nan=False)+'\n')
    out.mkdir(parents=True,exist_ok=False)
    queue=[]
    layouts=set()
    for n,key in enumerate(('quiet','common','positive','negative','reversal','mixed'),274):
        data,binding,spec=assemble_full(key)
        folder=out/f'run-{n}'
        folder.mkdir()
        original='common' if key in ('quiet','reversal') else key
        old,_,_=prepare('b1-'+original)
        deck=data['BENCH.cir'].decode()
        layouts.add(digest(deck.split('.tran ')[0].encode()))
        if key=='reversal':
            identity=read_json('inputs/reversal/MOTION_PROVENANCE.json')
            require(digest(data['ACTUATION.inc'])==identity['actuation'] and digest(data['WORLD_3D_STATES.npz'])==identity['world'],'Reversal identity')
        else:
            require(all(data[k]==old[k] for k in data if k!='BENCH.cir'),'Inherited inputs')
        for k,v in data.items():(folder/k).write_bytes(v)
        job=dict(**spec,run=n,sha256={k:digest(v) for k,v in data.items()},runtime_inputs=['BENCH.cir',LIB,OSDI,'ACTUATION.inc'])
        write(folder/'BUILD.json',job)
        write(folder/'STRUCTURAL_PREFLIGHT.json',binding)
        write(folder/'MECHANICAL_PREFLIGHT.json',dict(geometry=spec['geometry'],config=read_json('cells/stone.json'),source=spec['input'],motion_sha256=job['sha256']['WORLD_3D_STATES.npz'],world_integrations=0))
        (folder/'DECK.diff').write_text(''.join(difflib.unified_diff(old['BENCH.cir'].decode().splitlines(True),deck.splitlines(True),fromfile='b1-'+original,tofile=key)))
        queue.append(job)
    require(len(layouts)==1,'Case-dependent circuit')
    write(out/'INDEX.json',queue)
    return queue
