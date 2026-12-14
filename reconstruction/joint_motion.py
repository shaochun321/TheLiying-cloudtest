"""New force balance for centred triads. No circuit solver."""
from pathlib import Path
import numpy as np
from .bilateral import SPATIAL
from .stone_bench import GEOMETRY
from .fork_triad import mechanics

ROOT=Path('/workspace/output')
OLD=ROOT/'bilateral_x_mechanics_20261213'
RZ=ROOT/'joint_zx_mechanics'
T=ROOT/'joint_zx_translation'

def translations():
    T.mkdir(exist_ok=False)
    body=SPATIAL.RigidBody(**GEOMETRY)
    for tag in ('Tp','TplusZ'):
        t=np.arange(24001)*1e-4
        pulse=np.sin(np.pi*np.clip((t-.2)/1.2,0,1))**4
        theta=.05*pulse
        g=9.80665
        force=body.mass_kg*np.column_stack((0*t,g*np.sin(theta),g*np.cos(theta)+(.25*pulse if tag=='TplusZ' else 0)))
        torque=np.zeros_like(force)
        gravity=np.array([0,0,-g])
        w=SPATIAL.integrate(body,t,force,torque,gravity)
        np.savez_compressed(T/(tag+'_world.npz'),time_s=t,force_world_N=force,torque_body_N_m=torque,
                            gravity_world_m_s2=gravity,**w)
    mechanics(OLD,T/'fork',('Tp','TplusZ'),T,unique_translation=True)

if __name__=='__main__':
    translations()
