"""B1 experiment. One output topology, independent of stimulus, time or event labels."""
import io
import numpy as np
from .stone_bench import build, GEOMETRY, physical_module, SITES, ramp
from .verify import hierarchy, require

SINGLE = dict(stop=1.15, windows=dict(rest=(.02, .15, 'quiet'),
             stimulus=(.2, .55, 'forward'), recovery=(.55, 1.15, 'quiet')))
PEAK_NM, ONSET_S, RAMP_S = .0072, .2, .010


def single_world():
    """A 20 ms raised-cosine torque at the same peak as the steady scenario."""
    frontend = physical_module('spatial_frontend')
    body = frontend.RigidBody(**GEOMETRY)
    stop = SINGLE['stop']
    t = np.linspace(0, stop, 1 + round(stop / .0025))
    torque = np.zeros((len(t), 3))
    torque[:, 2] = PEAK_NM * (ramp(t, ONSET_S, RAMP_S) - ramp(t, ONSET_S + RAMP_S, RAMP_S))
    g = np.array([0., 0., -9.80665])
    support = np.tile(-body.mass_kg * g, (len(t), 1))
    solved = frontend.integrate(body, t, support, torque, g)
    require(np.max(abs(solved['position_m'])) < 1e-10, 'Unexpected translation')
    impulse = np.trapezoid(torque[:,2], t)
    require(abs(impulse - PEAK_NM * RAMP_S) < 1e-12, 'Torque impulse')
    require(abs(solved['omega_rad_s'][-1,2]*body.inertia[2]-impulse)<1e-8, 'Angular momentum')
    sensors = {'ot_'+name+'_specific_force_m_s2':frontend.point_specific_force(solved, pos, axis)
               for name,pos,axis in frontend.accelerometer_layout(body.sensor_radius_m) if name in SITES}
    buf = io.BytesIO()
    np.savez_compressed(buf, time_s=t, force_world_N=support, torque_body_N_m=torque,
                        gravity_world_m_s2=g, **solved, **sensors)
    return buf.getvalue(), dict(source='spatial_frontend.integrate', world_integrations=1,
           body=GEOMETRY, gravity_world_m_s2=g.tolist(), torque_peak_Nm=PEAK_NM,
           onset_s=ONSET_S, rise_and_fall_each_s=RAMP_S, torque_impulse_Nms=float(impulse))


def buffer_cards(lines, side):
    # Clone the same EKV geometries as the long arm, on new nodes. The only
    # input connection is the gates of the first CMOS pair at the existing rec.
    stem = f'reverse_full_sgw12{side}_'
    lookup = {s.split()[0]:s.split() for s in lines if s.strip()}
    source = stem+'rec'
    for i, stage in enumerate(('sh1','sh2','ab'),1):
        output = f'read_{side}_{i}' if i < 3 else f'sigma_{side}_recb'
        for polarity in ('p','n'):
            ref = lookup['n'+stem+'op_'+stage+polarity]
            yield ' '.join([f'nread_{side}_{i}{polarity}',output,source,*ref[3:]])
        yield f'cpar_read_{side}_{i} {output} 0 5e-14'
        source = output


def make_deck(readout, stop):
    require(readout in ('aqb','rec'), 'Unknown physical readout')
    original, spec = build('B',stop)
    lines = original.decode().splitlines()
    if readout=='rec':
        pins = ['sigma_f_recb','sigma_r_recb']
        declaration = next(i for i,s in enumerate(lines) if s.startswith('.subckt sigma_pair '))
        lines[declaration] += ' '+' '.join(pins)
        inst = next(i for i,s in enumerate(lines) if s.startswith('Xs_edge '))
        lines[inst] = ' '.join(lines[inst].split()[:-1]+pins+['sigma_pair'])
        end = lines.index('.ends sigma_pair')
        lines[end:end] = [row for side in 'fr' for row in buffer_cards(lines,side)]
        for side in 'fr':
            idx = next(i for i,s in enumerate(lines) if s.startswith('Xload_'+side+' '))
            card=lines[idx].split()
            require(card[1]==f'sigma_{side}_aqb','Unexpected prior driver')
            card[1]=f'sigma_{side}_recb'
            lines[idx]=' '.join(card)
    _, mos, _, instances = hierarchy(lines)
    require(len(mos)==(134 if readout=='rec' else 122),'Model count')
    nodes={n for terminals in mos.values() for n in terminals if n!='0'}
    probes=sorted({'v('+n+')' for n in nodes} - set(spec['expected']))
    for side in 'fr':
        trigger=f'sigma_{side}_'+('recb' if readout=='rec' else 'aqb')
        require(instances['xload_'+side]['ports']['trigger']==trigger,'Driver polarity or arm')
        for name in ('rdis','rr'):
            probes.append(f'@r.xs_edge.rreverse_full_sgw12{side}_{name}[i]')
        probes.extend([f'@c.xs_edge.creverse_full_sgw12{side}_rc[i]',
                       f'@r.xload_{side}.rreverse_full_pn_load[i]',
                       f'@c.xload_{side}.creverse_full_pn_load[i]'])
    at=next(i for i,s in enumerate(lines) if s.startswith('.tran '))
    lines[at:at]=['.save '+' '.join(probes[j:j+5]) for j in range(0,len(probes),5)]
    expected=spec['expected']+['i('+x+')' if x.startswith('@') else x for x in probes]
    require(len(expected)==len(set(expected)),'Aliased observation')
    spec.update(expected=expected,domain_devices=mos,readout=readout)
    return ('\n'.join(lines)+'\n').encode(),spec
