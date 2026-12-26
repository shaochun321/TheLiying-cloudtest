"""Stage C rigid-body projections. Writes only to a new candidate input directory."""
import csv, hashlib, json, sys
from pathlib import Path
import numpy as np
from scipy.integrate import cumulative_trapezoid
from scipy.spatial.transform import Rotation
from scipy.linalg import expm
import gate

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT/'TheLiying-cloudtest'))
from reconstruction.bilateral import project, stone_sources
from reconstruction.joint_zx import aggregate
C = ROOT/'output/VESTIBULAR_C'
DEST = ROOT/'output/Z_THETA_BATCH1/inputs'
T2 = 3.420
T = np.arange(5001)*.001

def deck(case):
    template = (ROOT/'output/D3_X_THETA_A200/f.cir').read_text()
    pre, tail = template.split('save all\n')
    pre=pre.replace('X_THETA f offline assembly only','Z_THETA '+case).replace('X_THETA.inc','Z_THETA.inc')
    pre=pre.replace('"f.pwl.inc"',f'"{case}.pwl.inc"').replace('5e-06 2.4 ', '5e-06 5.0 ')
    op='\nop\n'+tail.split('\nop\n')[1].split('delete all\n')[0]+'delete all\n'
    end='if op_verified\n'+tail.split('if op_verified\n')[1]
    obs=list(gate.spec(C))[1:]
    ids=[k[2:-1] for k in obs if k.startswith('i(@')]
    assert len(ids)==130 and len(obs)==1012
    return (pre+'save all\n'+'\n'.join('save '+k for k in ids)+op+
            ''.join('save '+(k[2:-1] if k.startswith('i(@') else k)+'\n' for k in obs)+end)

def pulse(start):
    x=(np.arange(len(T))-start)/150
    return np.where((x>0)&(x<1), np.sin(np.pi*x)**2, 0.)

def integrate(y):
    return cumulative_trapezoid(y,T,axis=0,initial=0)

def world(sign,control,geo):
    m=geo['body_mass_kg']
    inertia=np.asarray(geo['inertia_kg_m2'])
    gravity=np.asarray(geo['gravity_world_m_s2'])
    a,b=pulse(3000),pulse(3420)*int(not control)
    torque=4*sign*(b-a)[:,None]*np.eye(3)[1]*inertia
    alpha=torque/inertia
    omega=integrate(alpha)
    angle=integrate(omega)
    rot=Rotation.from_rotvec(angle)
    f=m*(-gravity[2]+.4*(a+b))/np.cos(angle[:,1])
    fw=f[:,None]*np.eye(3)[2]
    vel=integrate(fw/m+gravity)
    return dict(time_s=T,angle_rad=angle,attitude_xyzw=rot.as_quat(),force_world_N=fw,
        torque_body_N_m=torque,alpha_rad_s2=alpha,omega_rad_s=omega,
        velocity_m_s=vel,position_m=integrate(vel),specific_force_body_m_s2=rot.inv().apply(fw)/m)

def generate(dest=DEST):
    assert __debug__ and hashlib.sha256((C/'Z_THETA.inc').read_bytes()).hexdigest()=='4dd6348e220ba44640f806d191f468622c9c7c1e6fdd8f682a2eff4c5b79a017'
    dest.mkdir()
    mounts=json.loads((C/'addresses.json').read_text())['Z']
    geo=json.loads((C/'reflection.json').read_text())['geometry']
    pref,rows,inputs={},[],{}
    gap=(270+14.010-108.77)/1000
    rc=np.array([[-1,1],[1,-1-1/4.7]])/np.array([[.080],[.0376]])
    h=expm(rc*gap)@[2.942816,2.426569]
    for case in ('f','f_ctrl','r','r_ctrl'):
        sign=1 if case[0]=='f' else -1
        ctrl=case.endswith('_ctrl')
        w=world(sign,ctrl,geo)
        local=project(w,mounts)
        pwl=stone_sources(T,local,mounts)
        (dest/(case+'.pwl.inc')).write_text(pwl)
        (dest/(case+'.cir')).write_text(deck(case))
        parsed={}
        for node,body in zip(mounts,pwl.split('+ )\n')[:-1],strict=True):
            hdr,points=body.split('\n',1)
            assert hdr==f'V{node}_input {node}_input 0 PWL('
            x=np.fromstring(points.replace('+ ',''),sep=' ').reshape(-1,2)
            assert np.max(abs(x[:,0]-T))<1e-14 and np.array_equal(x[:,1],local[node])
            parsed[node]=x
        inputs[case]=parsed
        lead,late='rl' if sign==1 else 'lr'
        def station(s):
            u=np.array([local[f'{s}_stone_z_{i}'] for i in range(3)])
            return u,u.mean(axis=0),aggregate(T,u)[0]
        u,a,va=station(lead)
        v,b,vb=station(late)
        assert np.max(abs(a-9.80665-.8*pulse(3000)))<1e-12
        assert np.max(abs(b-9.80665-.8*pulse(3420)*int(not ctrl)))<1e-12
        np.savez_compressed(dest/(case+'_WORLD.npz'),**w,**local,lead_mean=a,late_mean=b,lead_V=va,late_V=vb)
        prefix=np.stack([x[:3421] for x in parsed.values()]).tobytes()
        assert pref.setdefault(case[0],prefix)==prefix
        rows.append(dict(case=case,lead=lead,prefix_sha256=hashlib.sha256(prefix).hexdigest(),
            B_pre_mean_dev=np.max(abs(b[:3421]-9.80665)),B_pre_unit_dev=np.max(abs(v[:,:3421]-9.80665)),
            B_pre_abs_uV=1e6*np.max(abs(vb[:3421])),A_peak_mV=1e3*max(va[:3421]),
            A_gap_min_mV=1e3*min(va[3150:3421]),A_gap_min_s=T[3150+np.argmin(va[3150:3421])],
            A_at_3420_mV=1e3*va[3420],B_post_peak_mV=1e3*max(vb[3420:]),
            end_angle_rad=w['angle_rad'][-1,1],end_omega=w['omega_rad_s'][-1,1],
            peak_Fz_N=max(w['force_world_N'][:,2]),end_z_m=w['position_m'][-1,2],end_v_m_s=w['velocity_m_s'][-1,2],
            conditional_gap_ms=gap*1000 if not ctrl else '',conditional_h1_V=h[0] if not ctrl else '',conditional_h2_V=h[1] if not ctrl else ''))
    for suffix in ('','_ctrl'):
        for key,x in inputs['f'+suffix].items():
            pair=('l' if key[0]=='r' else 'r')+key[1:]
            assert np.array_equal(x,inputs['r'+suffix][pair])
    with (dest/'MOTION.csv').open('x',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=rows[0])
        writer.writeheader()
        writer.writerows(rows)

if __name__=='__main__':
    generate()
