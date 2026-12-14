"""Read native accepted points using frozen voltage/event/charge thresholds."""
import numpy as np



def rising(raw,node,rail):
    high=raw[f'v({node})']>.5*raw[f'v({rail})']
    return raw['time'][np.flatnonzero(~high[:-1]&high[1:])+1]


def window_events(events,bounds):
    a,b=bounds
    return events[(events>=a)&(events<b)]


def charge_check(raw,instance,direction,bounds,limits):
    t=raw['time'];m=(t>=bounds[0])&(t<bounds[1])
    if np.count_nonzero(m)<3:
        return dict(status='UNMEASURED')
    current=sum(raw[f'i(@c.{instance}.{stem}{direction}{suffix}[i])'] for stem,suffix in
        [('creverse_full_sgw12','_cm'),('cpar_reverse_full_sgw12','_vm')])
    name=instance.replace('xsigma_','')+'sigma_'+direction+'_vm' if instance.startswith('xsigma_') else 'sigma_'+direction+'_vm'
    vm=raw['v('+name+')'][m]
    error=abs(float(np.trapezoid(current[m],t[m]))-(5e-9+5e-14)*float(vm[-1]-vm[0]))
    return dict(status='PASS' if error<=limits['membrane_capacitor_audit_C'] else 'FAIL',error_C=error)


def score_integrated(raw,spec,world_file,limits,mechanics):
    t=raw['time'];v=lambda n:raw['v('+n+')'];checks={};windows={}
    neuron_events={}
    for place in ("xplus","xminus"):
        for pol in 'pn':
            prefix=f'xg_xy_{place}.reverse_front_{pol}'
            neuron_events[place+'_'+pol]=rising(raw,prefix+'_col_q',f'xy_{place}_rail')
    for name,bounds in spec['phases'].items():
        m=(t>=bounds[0])&(t<bounds[1]);stamp=t[m]
        if len(stamp)<3:
            windows[name]=dict(status='UNMEASURED');continue
        populations={}
        for place in ("xplus","xminus"):
            for pol in 'pn':
                group=place+'_'+pol
                units=[len(window_events(rising(raw,f'xg_xy_{place}.reverse_front_{pol}_e{i}_q',f'xy_{place}_rail'),bounds)) for i in range(1,11)]
                populations[group]=dict(collector_events_s=window_events(neuron_events[group],bounds).tolist(),unit_counts=units,recruited_units=sum(count>0 for count in units))
        cm=(v('common_load')-v('relation_mid'))[m]
        cmcurrent=raw['i(@ccommon_load[i])'][m]
        cm_error=abs(float(np.trapezoid(cmcurrent,stamp))-1e-7*float(cm[-1]-cm[0]))
        source=((v('xplus_drive')+v('xminus_drive')-2*v('common_load'))/200000)[m]
        kcl=abs(float(np.trapezoid(source-cm/100000-cmcurrent,stamp)))
        row=dict(populations=populations,common_peak_V=float(abs(cm).max()),common_positive_peak_V=float(cm.max()),
                 common_charge_error_C=cm_error,common_integrated_KCL_C=kcl,
                 G0_input_range_V={p:[float((v(f'xy_{p}_port')-v(f'xy_{p}_zero'))[m].min()),float((v(f'xy_{p}_port')-v(f'xy_{p}_zero'))[m].max())] for p in ("xplus","xminus")})
        if spec['label']!='g0':
            row['sigma']={}
            for d in 'fr':
                events=window_events(rising(raw,f'sigma_{d}_q','relation_rail'),bounds)
                delta=(v(f'sigma_{d}_load')-v('relation_mid'))[m]
                charge=charge_check(raw,'xs_edge',d,bounds,limits)
                row['sigma'][d]=dict(events_s=events.tolist(),peak_V=float(abs(delta).max()),membrane_charge=charge)
                if name!='recovery':checks[name+'.'+d+'.charge']=charge['status']=='PASS'
        windows[name]=row
        if name!='recovery':
            checks[name+'.common_charge']=cm_error<=limits['membrane_capacitor_audit_C'] and kcl<=limits['membrane_capacitor_audit_C']
    with np.load(world_file) as world:
        for place in ("xplus","xminus"):
            stem='xy_'+place
            displacement=v(stem+'_displacement')
            cp,cm=v(stem+'_cap_plus'),v(stem+'_cap_minus')
            goal=np.interp(t,world['time_s'],world[f'ot_{place}_specific_force_m_s2'])
            residual=max(float(abs(v(stem+'_input')-goal).max()),
                float(abs(v(stem+'_sensed')+mechanics.natural_rate**2*mechanics.gap_m*(cp-cm)/(cp+cm)).max()),
                float(abs(cp*(1-displacement)-1).max()),float(abs(cm*(1+displacement)-1).max()))
            checks[place+'.physical_bridge']=bool(abs(displacement).max()<.1 and residual<=limits['mechanical_boundary'])
            export=v(place+'_drive')-v('relation_mid')-.4*(v(stem+'_p_at')-v(stem+'_n_at'))
            checks[place+'.signed_export_equation']=bool(abs(export).max()<=1e-8)
    quiet=limits['minimum_load_response_V']
    def recruited(name,group):return windows[name]['populations'][group]['recruited_units']==10 and bool(windows[name]['populations'][group]['collector_events_s'])
    def active(name,d):return bool(windows[name]['sigma'][d]['events_s']) and windows[name]['sigma'][d]['peak_V']>=quiet
    def silent(name,d):return not windows[name]['sigma'][d]['events_s'] and windows[name]['sigma'][d]['peak_V']<quiet
    if spec['label']=='g0':
        checks['positive.xplus_p']=recruited('positive','xplus_p')
        checks['positive.xminus_n']=recruited('positive','xminus_n')
        checks['positive.opposite_collectors_quiet']=all(not windows['positive']['populations'][g]['collector_events_s'] for g in ('xplus_n','xminus_p'))
        m=(t>=.20)&(t<.55)
        checks['positive.signed_export']=bool(np.max(v('xplus_drive')[m]-v('relation_mid')[m])>quiet and np.min(v('xminus_drive')[m]-v('relation_mid')[m])<-quiet)
    else:
        checks['rest.loads_quiet']=windows['rest']['common_peak_V']<quiet and all(silent('rest',d) for d in 'fr')
        if spec['label']=='common':
            checks['common.loaded_positive']=windows['common']['common_positive_peak_V']>=quiet
            checks['common.differential_quiet']=all(silent('common',d) for d in 'fr')
        if spec['label'] in ('positive','negative'):
            name=spec['label'];forward=name=='positive';on,off=('f','r') if forward else ('r','f')
            groups=('xplus_p','xminus_n') if forward else ('xplus_n','xminus_p')
            checks[name+'.afferents']=all(windows[name]['populations'][g]['collector_events_s'] for g in groups)
            checks[name+'.directionally_loaded']=active(name,on) and silent(name,off)
            checks[name+'.common_quiet']=windows[name]['common_peak_V']<quiet
        if spec['label']=='mixed':
            checks['mixed.directionally_loaded']=active('mixed','f') and silent('mixed','r')
            m=(t>=.47)&(t<.62)
            simultaneous=(v('common_load')[m]-v('relation_mid')[m]>=quiet)&(abs(v('sigma_f_load')[m]-v('relation_mid')[m])>=quiet)
            checks['mixed_late.coexist']=bool(np.any(simultaneous))
            windows['mixed_late']['rows_with_simultaneous_loads']=int(simultaneous.sum())
    return result(checks,windows,limits)


def result(checks,measurements,limits):
    failed=[name for name,ok in checks.items() if not ok]
    return dict(status='FAIL' if failed else 'PASS',checks={k:bool(v) for k,v in checks.items()},failed=failed,windows=measurements,
                original_voltage_gate_V=limits['minimum_load_response_V'],original_charge_gate_C=limits['membrane_capacitor_audit_C'])
