import unittest
import numpy as np
from reconstruction.joint_zx import circuit,station_bridge
from reconstruction.fork_delivery import source_files

class JointTests(unittest.TestCase):
    def test_cut_and_load(self):
        cards,saves,b=circuit()
        assert b['ekv']==2878 and b['subcircuits']['theta_core']==8
        for side,site in [('r','xplus'),('l','xminus')]:
            assert b['top']['r'+side+'_mon_aqb']==['xy_'+site+'_aqb','xy_'+site+'_rail','2e6']
            assert b['top']['rmon_'+side+'_fork_x']==[side+'_fork_x_gyro_aqb',side+'_fork_x_gyro_rail','2meg']
            for k in range(3):
                assert f'.save v({side}_stone_z_{k}_input)' in saves
                assert f'.save v({side}_fork_x_{k}_gyro_demod)' in saves
            for path in ('both','fork','stone','neither'):
                k=side+'_'+path
                a,bpin=b['theta_inputs'][k]
                assert a==(side+'_fork_x_gyro_aqb' if path in ('fork','both') else 'rail_'+k)
                assert bpin==('z_positive' if path in ('both','stone') else '0')
                assert b['mos']['xtheta_'+k+'.nreverse_full_pn_st_mp'][1]==bpin
        assert 'fork_native.py' in {p.name for p in source_files()}

    def test_bridge_modes(self):
        v=station_bridge(np.array([[1.]*6,[1.001]*3+[1.]*3,[1.001,.999,1,1,1,1]]))
        np.testing.assert_allclose(v['station'][[0,2]],0,atol=1e-13)
        np.testing.assert_allclose(v['relative'][1],0,atol=1e-13)
        assert v['station'][1,0]>0>v['station'][1,1]
        assert v['relative'][2,0]>0>v['relative'][2,1]
        np.testing.assert_allclose(v['current'].reshape(-1,2,3).sum(2),v['cross'],atol=1e-18)
