"""Warm F2 native-grid evidence. Two sequential, bounded passes after capture drains."""
import csv, tempfile
from relations import Recovery, project, compare
from collections import defaultdict
import numpy as np
from bridge import SOURCE, gate, read, require, save_new
from plan import CASES, TARGETS, ON, TRANSIT, COMMON, LOCAL, SITES, ARMS, WARM_REST, TAIL, END

YES,NO,NA='OBSERVED','NOT OBSERVED','UNMEASURED'
TH=read(SOURCE/'CONTRACT.json')['thresholds']

def devices():
    spec=gate.spec(SOURCE)
    with (SOURCE/'incidence.csv').open() as f:
        rows={r['device']:r for r in csv.DictReader(f)}
    out={}
    for col in spec:
        if not col.startswith('i(@'):
            continue
        name=col[3:-5]
        pins=rows[name]['terminals'].split()
        require(len(pins)==4 and all(k=='0' or 'v('+k+')' in spec for k in pins),'terminals')
        out[name]=(col,pins,{'nch':1,'pch':-1}[rows[name]['parameters_01_transit'].split()[0]])
    return out

def digital():
    g=[f'gw{k}_e{i}_q' for k in SITES for i in range(1,11)]
    g += ['gw'+k+'_col_'+q for k in SITES for q in ('q','qb')]
    for stem in ['gw'+k for k in SITES]+[b+r for b in ('sgw','thw','cdw') for r in ARMS]:
        if not stem.startswith('gw'):
            g.append(stem+'_q')
        g.extend(stem+'_op_'+v for v in ('p','aq','aqb'))
    return g

def voltage(data,n):
    if n=='0':
        return np.zeros_like(data['time'])
    return data['v('+n+')']

def injection(data,item):
    col,(d,g,s,b),ty=item
    bias=ty*(voltage(data,d)-voltage(data,s))
    return -ty*np.where(bias<0,-1.,1.)*data[col],bias

def blocks(cap,link):
    """Duplicate exactly one boundary sample. Integrals count each interval once."""
    prev=None
    for data in cap.blocks(link,False):
        if prev is not None:
            data={k:np.r_[prev[k],v] for k,v in data.items()}
        prev={k:v[-1] for k,v in data.items()}
        yield data

def edges(t,y,name,level,events):
    # RUN179 half-median threshold, complemented for active-low ports.
    low=name.endswith(('_aqb','_qb'))
    active=y<level if low else y>=level
    idx=np.flatnonzero(active[1:]!=active[:-1])
    for i in idx:
        when=t[i]+(level-y[i])*(t[i+1]-t[i])/(y[i+1]-y[i])
        events[name].append(dict(rising=bool(active[i+1]),s=float(when),lo=float(t[i]),hi=float(t[i+1])))

def spans(edge_list,start=9.,stop=END):
    state=False
    lo=start
    result=[]
    for e in edge_list:
        if e['s']<start:
            state=e['rising']
            continue
        if e['s']>stop:
            break
        if e['rising']:
            state=True
            lo=e['s']
        elif state:
            result.append((lo,e['s']))
            state=False
    if state:
        result.append((lo,stop))
    return result

def overlap(a,b):
    ta,tb=(sum(r-l for l,r in z) for z in (a,b))
    joint=sum(max(0.,min(x2,y2)-max(x1,y1)) for x1,x2 in a for y1,y2 in b)
    return dict(widths_s=[ta,tb],both_s=joint,exclusive_s=[ta-joint,tb-joint],
                shared_fraction=2*joint/(ta+tb) if ta+tb else None,
                occupancy='both' if ta and tb else 'one' if ta+tb else 'silent')

def history_episodes(ev):
    # Only observed overlaps. A write can start before aq rises or end after it.
    out=[]
    writes=spans(ev['gw2_col_qb'])
    for lo,hi in spans(ev['gw2_op_aq']):
        rising=lambda name:[e['s'] for e in ev[name] if e['rising'] and lo<=e['s']<=hi]
        out.append(dict(start_s=lo,end_s=hi,writes_s=rising('gw2_col_qb'),
                        write_intervals_touching_s=[w for w in writes if w[0]<hi and w[1]>lo],
                        arrival_gate_s={r:rising('gw'+k+'_op_aq') for r,k in [('12r','1'),('23f','3')]},
                        outgoing_p_s={r:rising('cdw'+r+'_op_p') for r in ('12r','23f')}))
    return out

def together(*sequences):
    x=sequences[0]
    for seq in sequences[1:]:
        x=[(max(a,c),min(b,d)) for a,b in x for c,d in seq if max(a,c)<min(b,d)]
    return x

def opportunity(events):
    # Directed aq/p intersection. Undefined without a receiving pulse.
    def ratio(a,b):
        x,y=spans(events[a+'_op_aq']),spans(events[b+'_op_p'])
        duration=sum(h-l for l,h in y)
        common=sum(h-l for l,h in together(x,y))
        return dict(open_s=duration,hit_s=common,fraction=common/duration if duration else None)
    pairs=[('gw'+s,'gw'+t) for s,t in ['12','21','23','32']]
    pairs+=[('cdw'+a,'cdw'+b) for a in ARMS for b in ARMS if a[:2]!=b[:2]]
    return {i+'_to_'+j:ratio(i,j) for i,j in pairs}

def classify(case,events,loads,drive,data_ok,card):
    tol=TH['event_time_tolerance_s']
    def enters(k):
        return [e['s'] for e in events[k] if e['rising'] and e['s']>=9.]
    def first(k):
        return next(iter(enters(k)),None)
    def verdict(ok,observed=True):
        return (YES if ok else NO) if data_ok and observed else NA
    parents={}
    for k,onset in zip(SITES,ON[case]):
        stem='gw'+k
        t=first(stem+'_col_q')
        counts=[len(enters(f'{stem}_e{i}_q')) for i in range(1,11)]
        holds=spans(events[stem+'_op_aq'])
        pulses=spans(events[stem+'_op_p'])
        valid=onset is not None and t is not None and t>=onset-tol and all(counts) and bool(holds)
        parents[k]=dict(first_s=t,cell_events=counts,entered=t is not None,valid=valid,
                        hold_s=holds,pulse_s=pulses,driven=onset is not None,
                        quiet=t is None and not pulses and not holds)
    arms={}
    for r in ARMS:
        a,b=r[:2] if r[2]=='f' else r[1::-1]
        sa,sb=parents[a]['first_s'],parents[b]['first_s']
        s,h,c,p,u=[first(k) for k in ('sgw'+r+'_q','thw'+r+'_q','cdw'+r+'_q','cdw'+r+'_op_p','cdw'+r+'_op_aq')]
        rail='pos' if r[2]=='f' else 'neg'
        order=parents[a]['valid'] and parents[b]['valid'] and sa<sb
        checks=dict(parent_order=order,source_to_sigma=s is not None and sa is not None and s>=sa-tol,
            arrival_to_theta=h is not None and sb is not None and h>=sb-tol,
            cdir_after_both=None not in (c,s,h) and c>=max(s,h)-tol,
            enter_hold=None not in (p,u,c) and min(p,u)>=c-tol,
            driver=drive[r]['excess_C']>0 and drive[r]['active_peak_A']>drive[r]['rest_max_A'],
            load=loads[rail]['peak_V']>=TH['active_rail_V'] and u is not None
                 and loads[rail]['peak_s']>=u-tol)
        # Keep the original global peak test; also inspect the rail while THIS
        # branch is gated and supplying above-rest drain current.
        own=drive[r]['coincident_peak_V']
        own_ok=(own is not None and own>=TH['active_rail_V'] and u is not None and
                drive[r]['coincident_peak_s']>=u-tol)
        gated_checks=dict(checks,load=own_ok)
        arms[r]=dict(target=r in TARGETS[case],first_s=dict(sigma=s,theta=h,cdir=c,p=p,aq=u),
            q_count=len(enters('cdw'+r+'_q')),p_count=len(enters('cdw'+r+'_op_p')),
            hold_s=spans(events['cdw'+r+'_op_aq']),driver=drive[r],rail=rail,checks=checks,
            joint=verdict(all(checks.values())),coincident_load=verdict(own_ok),
            gated_joint=verdict(all(gated_checks.values())),
            gated_unmet=[k for k,v in gated_checks.items() if not v],
            unmet=[k for k,v in checks.items() if not v])
    wanted=TARGETS[case]
    off=[r for r in ARMS if r not in wanted]
    clean=all(not arms[r]['q_count'] and not arms[r]['p_count'] and not arms[r]['hold_s'] for r in off)
    inherited=all(arms[r]['joint']==YES for r in wanted)
    # Two sequential drives can have only one global argmax on the shared rail.
    # Preserve the F1 predicate separately and require synchronized drive in F2.
    matched=all(arms[r]['gated_joint']==YES for r in wanted) and (case==TRANSIT or inherited)
    parent_overlap=together(*(parents[k]['hold_s'] for k in SITES))
    rails_quiet={k:y['max_abs_V']<=TH['quiet_rail_V'] for k,y in loads.items()}
    active_inputs=all(p['valid'] for p in parents.values() if p['driven'])
    criteria={}
    if case==TRANSIT:
        incoming=arms['12f']['first_s']
        outgoing=arms['23f']['first_s']
        def before(a,b):
            return a is not None and b is not None and a<b
        mid=parents['2']['hold_s']
        writes=spans(events['gw2_col_qb'])
        related=[(l,h) for l,h in mid if incoming['theta'] is not None and l<=incoming['theta']<h
                 and any(x<h and y>l and outgoing['theta'] is not None and x<outgoing['theta']
                         for x,y in writes)]
        criteria=dict(ordered_entries=before(incoming['p'],outgoing['p']),
                      one_center_episode=len(mid)==1 and bool(related),negative_rail_quiet=rails_quiet['neg'])
    if case==COMMON:
        active_inputs=active_inputs and bool(parent_overlap)
        criteria=dict(both_rails_quiet=all(rails_quiet.values()))
    if case==LOCAL:
        criteria=dict(C_collector_and_output_quiet=parents['3']['quiet'],positive_rail_quiet=rails_quiet['pos'])
    participants=[arms[r]['hold_s'] for r in wanted]
    return dict(case=case,data_ok=data_ok,parents=parents,arms=arms,opposite_quiet=clean,
                directional_pair=verdict(matched and clean and all(criteria.values()),active_inputs),
                with_global_peak_rule=verdict(inherited and clean and all(criteria.values()),active_inputs),
                valid_parent_opportunity=active_inputs,additional_checks=criteria,all_G0_overlap_s=parent_overlap,
                overlap=overlap(*participants) if len(participants)==2 else None,
                all_pair_overlap={a+'_'+b:overlap(arms[a]['hold_s'],arms[b]['hold_s'])
                                  for a in ARMS[:2] for b in ARMS[2:]},
                center_occupancy=history_episodes(events),same_write_causality=NA,
                child_readout=NA,universal_direction=NA,loads=loads,local_recovery=card)

def score(cap,link,case,dest):
    require(case in CASES,'case')
    dest.mkdir()
    dev=devices()
    drivers={r:'nagw'+r+'_cp' for r in ARMS}
    channels={n:dict(peak_A=0.,reverse=0,equal=0,net_C=0.,left_C=0.,right_C=0.) for n in dev}
    drive={r:dict(rest_max_A=-1e30,active_peak_A=0.,excess_C=0.,active_s=0.,coincident_peak_V=None,coincident_peak_s=None,
                       alone_excess_C=0.,shared_excess_C=0.,shared_s=0.) for r in ARMS}
    warm_rows=0
    warm_fail=set()
    count=0
    por_ok=True
    with tempfile.TemporaryFile(dir='/tmp') as tmp:
        for x in cap.blocks(link,True):
            t=x['time']
            count+=len(t)
            v=lambda n:voltage(x,n)
            tmp.write(v('vdd').astype('<f8',copy=False).tobytes())
            rest=(WARM_REST[0]<=t)&(t<WARM_REST[1])
            n,bad=gate.powered(x)
            warm_rows+=n
            warm_fail.update(bad)
            on=t>=WARM_REST[0]
            por_ok &= bool(np.all((v('por_ok')>.9*v('vdd'))[on]&(v('por_hold')<.1*v('vdd'))[on]
                                  &(v('vdd')[on]>2.9)&(v('vdd')[on]<=3.01)))
            if n:
                for r,name in drivers.items():
                    z=injection(x,dev[name])[0]
                    drive[r]['rest_max_A']=max(drive[r]['rest_max_A'],float(z[rest].max()))
        require(count==cap.done and count>1,'extent')
        tmp.seek(0)
        level=float(np.median(np.fromfile(tmp,dtype='<f8'),overwrite_input=True)/2)
    require(np.isfinite(level) and level>0,'median')
    data_ok=bool(warm_rows and not warm_fail and por_ok)
    ev=defaultdict(list)
    sig=digital()
    analog={}
    loads={k:dict(peak_V=-1e30,peak_s=None,peak_C=0.,tail_abs_V=0.,Q_R_C=0.,max_abs_V=0.,
                  channel_sum_C=0.,baseline_start_V=None,final_V=None) for k in ('pos','neg')}
    quiet=True
    recovery_gaps={r:Recovery() for r in ARMS}
    total=0
    samples=[]
    last_event=None
    for x in blocks(cap,link):
        t=x['time']
        offset=int(total>0)
        total+=len(t)-offset
        v=lambda n:voltage(x,n)
        dt=np.diff(t)
        mask=t>=WARM_REST[0]
        tail=t>=TAIL[0]
        def integral(y):
            return float(np.dot(.5*(y[1:]+y[:-1]),dt))
        for name in sig:
            edges(t,v(name),name,level,ev)
        if tail.any():
            for n in sig:
                if n.endswith(('_qb','_aqb')):
                    quiet &= bool(np.all(v(n)[tail]>=level))
                else:
                    quiet &= bool(np.all(v(n)[tail]<level))
        currents={}
        for name,item in dev.items():
            z,d=injection(x,item)
            currents[name]=z
            y=channels[name]
            y['peak_A']=max(y['peak_A'],float(abs(z).max()))
            y['reverse']+=int((d[offset:]<0).sum())
            y['equal']+=int((d[offset:]==0).sum())
            y['net_C']+=integral(z)
            y['left_C']+=float(np.dot(z[:-1],dt))
            y['right_C']+=float(np.dot(z[1:],dt))
        def measure(k,z):
            a=analog.setdefault(k,dict(min_after_rest=1e30,max_after_rest=-1e30,integral_full=0.,last=0.))
            if mask.any():
                a['min_after_rest']=min(a['min_after_rest'],float(z[mask].min()))
                a['max_after_rest']=max(a['max_after_rest'],float(z[mask].max()))
            a['integral_full']+=integral(z)
            a['last']=float(z[-1])
        for k in SITES:
            measure('thermal_W_'+k,x['i(vqes'+k+')'])
            measure('self_heat_W_'+k,x['i(vqhs'+k+')'])
            measure('baseline_delta_V_'+k,v('s'+k+'_s')-v('s'+k+'_m'))
            measure('history_V_'+k,v('hw'+k))
            measure('history_exchange_A_'+k,(v('hsw'+k+'_h1')-v('hw'+k))/1e6)
            measure('history_leak_A_'+k,v('hw'+k)/4.7e6)
        measure('supply_A',-x['i(vsrc)'])
        for n in ('vdd','vrest','vmid','vthe','vthr'):
            measure(n+'_V',v(n))
        for e in ('12','23'):
            mid=v('spws'+e)
            measure('dV_'+e,v('spw'+e[0])-mid)
            measure('I800_A_'+e,(mid-v('spw'+e[1]))/800000)
            measure('I200_A_'+e,(v('spw'+e[0])-mid)/200000)
        for r in ARMS:
            active=mask&(v('cdw'+r+'_op_aqb')<level)
            y=drive[r]
            z=currents[drivers[r]]
            if active.any():
                y['active_peak_A']=max(y['active_peak_A'],float(z[active].max()))
            y['active_s']+=integral(active.astype(float))
            y['excess_C']+=integral((z-y['rest_max_A'])*active)
            buddy=('23' if r[:2]=='12' else '12')+r[2]
            shared=active&(v('cdw'+buddy+'_op_aqb')<level)
            y['shared_s']+=integral(shared.astype(float))
            y['alone_excess_C']+=integral((z-y['rest_max_A'])*(active&~shared))
            y['shared_excess_C']+=integral((z-y['rest_max_A'])*shared)
            valid=active&(z>y['rest_max_A'])
            if valid.any():
                rail=v('load_'+('pos' if r[-1]=='f' else 'neg'))-v('vmid')
                i=np.flatnonzero(valid)[int(rail[valid].argmax())]
                if y['coincident_peak_V'] is None or rail[i]>y['coincident_peak_V']:
                    y.update(coincident_peak_V=float(rail[i]),coincident_peak_s=float(t[i]))
            stem='ncdw'+r+'_'
            terms={n:currents[stem+n] for n in ('rm_mo','kh','sh1','dis','porm')}
            vm=v('cdw'+r+'_vm')
            terms['leak']=(v('vrest')-vm)/1e6
            net=sum(terms.values())
            recovery_gaps[r].add(t,v('cdw'+r+'_q')>=level,vm,terms)
            measure('vm_net_A_'+r,net)
            for n in ('hs','hc','hcg','rec'):
                measure(n+'_V_'+r,v('cdw'+r+'_'+n))
            for z in ('sgw','thw','cdw'):
                measure(z+'_vm_minus_h_V_'+r,v(z+r+'_vm')-v(z+r+'_h'))
            measure('ota_injection_A_'+r,currents['nsgw'+r+'_ota_m4']+currents['nsgw'+r+'_ota_m2'])
        # Save native samples either side of each public transition and writing
        # edge, including the first transition across a compressed block seam.
        triggered=np.zeros(len(t)-1,dtype=bool)
        for k in sig:
            if '_e' not in k:
                logic=v(k)>=level
                triggered|=(logic[1:]!=logic[:-1])&(t[1:]>=9.)
        for i in np.flatnonzero(triggered):
            for j in (i,i+1):
                if float(t[j])==last_event:continue
                last_event=float(t[j])
                s={'t_s':last_event,'vdd_V':float(v('vdd')[j]),'vmid_V':float(v('vmid')[j])}
                for k in SITES:
                    for n in ('gw'+k+'_col_qb','gw'+k+'_op_aq','hsw'+k+'_h1','hw'+k):
                        s[n+'_V']=float(v(n)[j])
                for r in ARMS:
                    for n in ('thw'+r+'_vm','cdw'+r+'_hs','cdw'+r+'_hc','cdw'+r+'_vm',
                              'cdw'+r+'_op_p','cdw'+r+'_op_aq','cdw'+r+'_op_aqb'):
                        s[n+'_V']=float(v(n)[j])
                    for n in ('nthw'+r+'_st_mh','nthw'+r+'_st_mp','nagw'+r+'_cp'):
                        s[n+'_injection_A']=float(currents[n][j])
                for side in loads:
                    s[side+'_V']=float(v('load_'+side)[j]-v('vmid')[j])
                samples.append(s)
        for side,y in loads.items():
            z=v('load_'+side)-v('vmid')
            if mask.any() and z[mask].max()>y['peak_V']:
                i=np.flatnonzero(mask)[int(np.argmax(z[mask]))]
                y.update(peak_s=float(t[i]),peak_V=float(z[i]),peak_C=float(z[i])*1e-6)
            y['Q_R_C']+=integral(z/100000.)
            if y['baseline_start_V'] is None:y['baseline_start_V']=float(z[0])
            y['final_V']=float(z[-1])
            y['channel_sum_C']+=sum(integral(currents[drivers[r]]) for r in ARMS if (r[-1]=='f')==(side=='pos'))
            if mask.any():y['max_abs_V']=max(y['max_abs_V'],float(abs(z[mask]).max()))
            if tail.any():
                y['tail_abs_V']=max(y['tail_abs_V'],float(abs(z[tail]).max()))
    require(total==count,'second pass')
    recovery=quiet and all(y['tail_abs_V']<=TH['quiet_rail_V'] for y in loads.values())
    for y in loads.values():
        y['C_delta_V_C']=1e-6*(y['final_V']-y['baseline_start_V'])
        y['channel_minus_RC_C']=y['channel_sum_C']-y['Q_R_C']-y['C_delta_V_C']
    pair=classify(case,ev,loads,drive,data_ok,(YES if recovery else NO) if data_ok else NA)
    result=dict(rows=count,case=case,logic_level_V=level,channels=channels,analog=analog,
                warm_samples=warm_rows,warm_bad=sorted(warm_fail),powered_por_ok=por_ok,
                edge_times='active entry/exit, linear estimate with native brackets')
    for n in sig:
        ev.setdefault(n,[])
    save_new(dest/'EVENTS.json',dict(ev))
    save_new(dest/'CLIPS.json',samples)
    save_new(dest/'OPPORTUNITY.json',opportunity(ev))
    save_new(dest/'RELATIONS.json',dict(projection=project(ev,spans),
        recovery={r:o.result() for r,o in recovery_gaps.items()}))
    save_new(dest/'PAIR.json',pair)
    save_new(dest/'SCORE.json',result)
    return result
