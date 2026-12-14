"""Metrics on native points only. Electronics, selectivity and physical claims are separate."""
import re
import json
import numpy as np
from .b1_score import rising, charge_check, window_events
from .b1_audit import check_trace, gear_diagnostic, LIMITS, ledger
from .native_archive import load_raw
from .verify import require
from .compose import read_json


def functional(w,goal):
    active={k:bool(w[k]['events_s']) and w[k]['peak_V']>=LIMITS['minimum_load_response_V'] for k in 'fr'}
    quiet={k:not w[k]['events_s'] and w[k]['peak_V']<LIMITS['minimum_load_response_V'] for k in 'fr'}
    return {'quiet':quiet['f'] and quiet['r'],'forward':active['f'] and quiet['r'],
            'reverse':active['r'] and quiet['f'],'observe':None}[goal]


def overlap(t,mask):
    # Duration is the sum of spans with both endpoints active. No uniform-grid assumption.
    return dict(rows=int(mask.sum()),seconds=float(np.diff(t)[mask[:-1]&mask[1:]].sum()))


def evaluate(folder,raw):
    read=lambda file:json.loads((folder/file).read_bytes())
    spec=read('BUILD.json')
    obs=read('STRUCTURAL_PREFLIGHT.json')
    log=(folder/'ngspice.log').read_text(errors='replace')
    v=load_raw(raw)
    op=load_raw(folder/'READY_OP.raw',op=True)
    t=v['time']
    counts=re.findall(r'^Accepted timepoints\s*=\s*(\d+)',log,re.M)
    require(counts and int(counts[-1])==len(t),'Solver row count')
    require(set(v)==set(obs['expected']),f"Vector difference {sorted(set(v)^set(obs['expected']))}")
    windows={name:w[:2] for name,w in spec['windows'].items()}
    check_trace(v,spec['stop_s'],windows,obs['expected'])
    V=lambda k:v['v('+k+')']
    rail=V('relation_rail')
    delta=max(abs(float(value[0]-v[key][0])) for key,value in op.items())
    op_ok=(delta<=LIMITS['sensor_match_V'] and rail[0]>2.9 and V('relation_por')[0]<rail[0]/2 and
           V('xbias_relation.reverse_por_ok')[0]>rail[0]/2 and
           all(V('sigma_'+d+'_q')[0]<rail[0]/2 for d in 'fr'))
    domain=ledger.model_domain(v,obs['domain_devices'])
    require(domain['covered']==len(obs['domain_devices']),'Partial domain')
    cfg=read_json('cells/stone.json')
    residual=0.
    ranges=[]
    with np.load(folder/'WORLD_3D_STATES.npz') as world:
        for side in ['xplus','xminus']:
            get=lambda k:V('xy_'+side+'_'+k)
            x=get('displacement')
            cp,cm=get('cap_plus'),get('cap_minus')
            expected=np.interp(t,world['time_s'],world[f'ot_{side}_specific_force_m_s2'])
            residual=max(residual,float(abs(get('input')-expected).max()),
                         float(abs(cp*(1-x)-1).max()),float(abs(cm*(1+x)-1).max()),
                         float(abs(get('sensed')+(2*np.pi*cfg['proof_mass_frequency_Hz'])**2*cfg['proof_mass_gap_m']*(cp-cm)/(cp+cm)).max()))
            ranges.append(float(abs(x).max()))
    ports=lambda suffix:V('xy_xplus_'+suffix)-V('xy_xminus_'+suffix)
    port=ports('port')-ports('zero')
    history=ports('hist')-ports('zero') if spec['variant']=='B' else port
    signals={'input_diff':ports('input'),'sensed_diff':ports('sensed'),'base_diff':ports('base'),
             'history_diff_V':history,'port_diff_V':port,'space_diff_V':V('space_plus')-V('space_minus'),
             'adapter_diff_V':V('xs_edge.adapted_p')-V('xs_edge.adapted_m')}
    pickups={}
    if spec['variant']=='B':
        for side in ['xplus','xminus']:
            x=V('xy_'+side+'_tap')
            pickups[side]=[float(x.min()),float(x.max())]
    hardware=dict(mechanics=bool(max(ranges)<.1 and residual<=LIMITS['mechanical_boundary']),
                  startup=bool(op_ok),domain=domain['result']=='PASS',
                  pickup_range=all(lo>0 and hi<3 for lo,hi in pickups.values()))
    events={d:rising(v,f'sigma_{d}_q','relation_rail') for d in 'fr'}
    load={d:abs(V(f'sigma_{d}_load')-V('relation_mid')) for d in 'fr'}
    together=(load['f']>=LIMITS['minimum_load_response_V'])&(load['r']>=LIMITS['minimum_load_response_V'])
    results={}
    failures=[]
    errors=[]
    for name,(a,b,goal) in spec['windows'].items():
        mask=(t>=a)&(t<b)
        row=dict(goal=goal,rows=int(mask.sum()),overlap=overlap(t,together&mask))
        for d in 'fr':
            e=window_events(events[d],(a,b))
            q=charge_check(v,'xs_edge',d,(a,b),LIMITS)
            row[d]=dict(events_s=e.tolist(),peak_V=float(load[d][mask].max()),charge=q)
            if name not in ('recovery','transition','late') and q['status']!='PASS':
                errors.append(name+'.'+d)
        row['pass']=functional(row,goal)
        if row['pass'] is False:
            failures.append(name)
        row['range']={k:[float(x[mask].min()),float(x[mask].max())] for k,x in signals.items()}
        results[name]=row
    latency={}
    if spec['case']=='reversal':
        first=np.flatnonzero((t>=.50)&(signals['input_diff']<0))
        require(len(first)>0,'Reversal missing')
        onset=t[first[0]]
        latency['first_negative_input_s']=float(onset)
        for k,m in [('port',port<0),('adapter',signals['adapter_diff_V']<0),
                    ('load',load['r']>=LIMITS['minimum_load_response_V'])]:
            candidate=t[(t>=onset)&m]
            latency[k+'_delay_s']=float(candidate[0]-onset) if candidate.size else None
        e=events['r'][events['r']>=onset]
        latency['spike_delay_s']=float(e[0]-onset) if e.size else None
    return dict(rows=len(t),columns=len(v),last_s=float(t[-1]),op_delta_V=delta,hardware=hardware,
                pickup_range_V=pickups,mechanical_error=residual,max_gap_fraction=max(ranges),
                domain=domain,function='FAIL' if failures else 'PASS',functional_failures=failures,
                qualified_bench=bool(all(hardware.values()) and not failures),windows=results,
                reversal=latency,overlap=overlap(t,together),gear={d:gear_diagnostic(v,d) for d in 'fr'},
                peak_branch_currents_A={k:float(abs(x).max()) for k,x in v.items() if k.startswith('i(@r')},
                charge_failures=errors,membrane_audit='FAIL' if errors else 'PASS',
                full_network='UNMEASURED',terminal_ledger='UNMEASURED',full_energy='UNMEASURED')
