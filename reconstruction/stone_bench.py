"""Small two-site bench. All motion is specified by forces and torques or frozen World data."""
import io
import numpy as np
from .compose import (read_json, HERE, LIB, OSDI, Q1, HOST, SITES, stone_actuation,
                      stone, cell, rows, physical_module, BIAS_PINS)
from .verify import hierarchy, require, digest

GEOMETRY = dict(mass_kg=1.,cuboid_side_m=(.34641016151377546,)*3,sensor_radius_m=.1)
HARDWARE = dict(couple_ohm=120e6,average_ohm=100e3,pickoff_V_per_m_s2=.1,
                pickup_output_ohm=200.,pickoff_C_F=50e-15)
# Windows are frozen stimulus and observer settings only. No signal in the
# netlist is selected by an expected direction, time window or case result.
TESTS = {
 'common':dict(stop=1.15,source='common',windows={'common':(.2,.55,'quiet'),'recovery':(.55,1.15,'quiet')}),
 'sustained':dict(stop=1.85,windows={'positive':(.2,1.85,'forward'),'late':(1.55,1.85,'forward')}),
 'withdraw':dict(stop=1.15,source='positive',windows={'positive':(.2,.55,'forward'),'recovery':(.55,1.15,'observe')}),
 'reversal':dict(stop=1.6,windows={'before':(.2,.5,'forward'),'transition':(.5,.6,'observe'),
             'after':(.6,.95,'reverse'),'recovery':(1.,1.6,'observe')}),
 'mixed':dict(stop=1.35,source='mixed',windows={'common_only':(.2,.35,'quiet'),
             'mixed':(.35,.70,'forward'),'late':(.47,.62,'forward'),'recovery':(.7,1.35,'observe')}),
 'gravity':dict(stop=1.15,windows={'positive':(.2,.55,'forward'),'recovery':(.55,1.15,'observe')})
}
for spec in TESTS.values():
    spec['windows']={'rest':(.02,.15,'quiet'),**spec['windows']}


def ramp(t, onset, width=.05):
    return .5*(1-np.cos(np.pi*np.clip((t-onset)/width,0,1)))


def world(case):
    spec=TESTS[case]
    if 'source' in spec:
        src=spec['source']
        data=(HERE/'inputs'/src/'WORLD_3D_STATES.npz').read_bytes()
        require(digest(data)==read_json('frozen.json')['cases']['b1-'+src]['world'],'World hash')
        return data,dict(source=src,world_integrations=0)
    spatial=physical_module('spatial_frontend')
    body=spatial.RigidBody(**GEOMETRY)
    t=np.linspace(0,spec['stop'],1+round(spec['stop']/.0025))
    torque=np.zeros((len(t),3))
    # World applies the original torsional stimulus. A reversal changes torque
    # sign continuously over 50 ms, then releases the opposite torque at 950 ms.
    drives={'sustained':ramp(t,.20),'reversal':ramp(t,.20)-2*ramp(t,.50)+ramp(t,.95),
            'gravity':ramp(t,.20)-ramp(t,.50)}
    torque[:,2]=.0072*drives[case]
    # The body begins aligned with the inertial coordinate system. For the
    # gravity case world +Y is up. A support force holds the center stationary.
    g=np.array([0.,-9.80665,0.]) if case=='gravity' else np.array([0.,0.,-9.80665])
    support=np.tile(-body.mass_kg*g,(len(t),1))
    solved=spatial.integrate(body,t,support,torque,g)
    sensors={'ot_'+name+'_specific_force_m_s2':spatial.point_specific_force(solved,pos,axis)
             for name,pos,axis in spatial.accelerometer_layout(body.sensor_radius_m) if name in SITES}
    require(np.max(abs(solved['position_m']))<1e-10,'Unexpected translation')
    buf=io.BytesIO()
    np.savez_compressed(buf,time_s=t,force_world_N=support,torque_body_N_m=torque,
                        gravity_world_m_s2=g,**solved,**sensors)
    return buf.getvalue(),dict(source='spatial_frontend.integrate',world_integrations=1,
                               body=GEOMETRY,gravity_world_m_s2=g.tolist())


def station(site,variant):
    stem='xy_'+site
    config=read_json('cells/stone.json')
    lines=list(stone('xy',site,True))
    require(lines[0].startswith('Xg_') and lines[-1].startswith('E_'),'Tap boundary')
    yield f'V{stem}_supply {stem}_vsrc 0 3'
    yield f'B{stem}_zero {stem}_zero 0 V={{v({stem}_vsrc)*1.9/3}}'
    # Retain mechanical dynamics, independent base RCs and history port.
    hist=stem+'_port' if variant=='A' else stem+'_hist'
    for card in lines[1:-1]:
        yield card.replace(stem+'_port',hist)
    # Passive component of the original G0 input only. No G0 neurons.
    yield f'R{stem}_avg {hist} {stem}_avg 2meg'
    yield f'C{stem}_avg {stem}_avg 0 2u'
    yield f'C{stem}_hist {hist} 0 50f'
    if variant=='B':
        # Continuous pickoffs referenced to midrail; the two equal arms
        # form an actual floating resistive midpoint before compression.
        scale=HARDWARE['pickoff_V_per_m_s2']
        yield f'B{stem}_pickup {stem}_emf relation_mid V={{v({stem}_sensed)*{scale}*v({stem}_vsrc)/3}}'
        yield f'R{stem}_feed {stem}_emf {stem}_tap {HARDWARE["pickup_output_ohm"]}'
        yield f'C{stem}_tap {stem}_tap 0 {HARDWARE["pickoff_C_F"]}'
        yield f'R{stem}_bridge {stem}_tap bridge_center {HARDWARE["average_ohm"]}'
        lim=config['g0_difference_limit_V']
        gain=config['g0_small_signal_gain_V_per_m_s2']/(lim*scale)
        yield (f'B{stem}_read {stem}_port_drive {stem}_zero V={{v({stem}_vsrc)*{lim}/3*'
               f'tanh({gain:.17g}*v({stem}_tap,bridge_center))}}')
        yield f'R{stem}_rdout {stem}_port_drive {stem}_port {config["loaded_output_R_ohm"]}'
        yield f'R{stem}_rdload {stem}_port {stem}_zero {config["load_ohm"]}'


def build(variant,stop):
    require(variant in ('A','B'),'Unknown topology')
    cards=['* B1 small bench | actual spatial exchange, two Sigma arms and two loads',
           f'.include "{LIB}"','.subckt isolated_bias '+BIAS_PINS+' reverse_irefp_n',
           *cell('bias_body'),'.ends isolated_bias',*cell('sigma_double'),*cell('load_driver'),
           *cell('cm_adapter'),'.include "ACTUATION.inc"',rows('circuits/common_load')[0]]
    for site in SITES:
        cards.extend(station(site,variant))
    if variant=='A':
        cards.append(f'R_baseline_exchange xy_xplus_base xy_xminus_base {HARDWARE["couple_ohm"]}')
    cards.extend(cell('b1_exchange'))
    cards.extend(rows('circuits/differential_load'))
    top,mos,aliases,inst=hierarchy(cards)
    observed={pin for pins in mos.values() for pin in pins if pin!='0'}
    observed.update(['space_div','relation_rest','relation_mid','relation_rail','relation_iref',
                     'sigma_f_load','sigma_r_load','sigma_f_vm','sigma_r_vm','sigma_f_q','sigma_r_q',
                     'xs_edge.adapted_p','xs_edge.adapted_m','relation_por','xbias_relation.reverse_por_ok'])
    currents=['i(v.xbias_relation.vreverse_src)']
    for site in SITES:
        stem='xy_'+site
        suffixes=['input','displacement','cap_plus','cap_minus','sensed','base','port','port_drive','zero','avg']
        if variant=='B':
            suffixes+=['emf','tap','hist','hist_drive']
            observed.add('bridge_center')
            currents.extend([f'@r{stem}_feed[i]',f'@r{stem}_bridge[i]',f'@r{stem}_rdout[i]'])
        observed.update(stem+'_'+x for x in suffixes)
        currents.append(f'@r{stem}_output[i]')
    if variant=='A':
        currents.append('@r_baseline_exchange[i]')
    for side in 'fr':
        currents.extend([f'@c.xs_edge.creverse_full_sgw12{side}_cm[i]',
                         f'@c.xs_edge.cpar_reverse_full_sgw12{side}_vm[i]',
                         f'@r.xs_edge.rreverse_full_sgw12{side}_rm[i]'])
    vectors=['v('+n+')' for n in sorted(observed)]+currents
    protocol=rows('protocols/b1')
    cards.extend([x for x in protocol if x.startswith(('.options ','.temp '))])
    cards.extend('.save '+' '.join(vectors[i:i+7]) for i in range(0,len(vectors),7))
    cards.extend([f'.tran 5e-06 {stop:g} 0 0.000125','.control','pre_osdi ./ekv26_linux.osdi',
                  'set num_threads=1','set filetype=binary','echo TG3_READY_OP_ATTEMPTED','op',
                  'write READY_OP.raw v(relation_rail) v(relation_por) v(relation_mid) v(sigma_f_vm) v(sigma_r_vm) v(sigma_f_q) v(sigma_r_q) v(sigma_f_load) v(sigma_r_load)',
                  'echo TG3_READY_TRANSIENT_STARTED','run accepted.raw','rusage all','quit','.endc','.end'])
    expected=['time']+['i('+x+')' if x.startswith('@') else x for x in vectors]
    return ('\n'.join(cards)+'\n').encode(),dict(domain_devices=mos,expected=expected,variant=variant,hardware=HARDWARE)
