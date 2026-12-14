import unittest
import numpy as np
from reconstruction.triad import layout,geometry,build,project,network,GROUP
from reconstruction.triad_static import snapshot


class TriadTests(unittest.TestCase):
    def test_physical_addresses(self):
        t=layout()
        assert geometry(t)['min_center_distance_m']>0
        assert len({a['group'] for a in t.values()})==12
        world={'time_s':np.arange(2.),'omega_rad_s':np.zeros((2,3)),
               'alpha_rad_s2':np.array([[0,0,0],[1,0,0]]),
               'specific_force_body_m_s2':np.zeros((2,3))}
        data=project(world,t)
        y=[data[GROUP+'_'+str(i)][1] for i in range(3)]
        assert np.ptp(y)>0 and abs(np.mean(y))<1e-14
    
    
    def test_no_g0_fanout(self):
        cards,obs,mos=build()
        baseline=network(.01)[0]
        end=cards.index('.ends g0_sensor')+1
        assert cards[2:end]==baseline[2:end]
        assert len(obs)==len(set(obs))
        assert len([s for s in obs if '_e' in s and s.endswith('_vm')])==20
        assert sum(s.startswith('Rsum') for s in cards)==3
    
    
    def test_cancellation_keeps_ports(self):
        s=snapshot([.01,0,-.01],[0]*3)
        assert abs(s['delta_V'])<1e-12
        assert np.ptp(s['history_V'])>.01 and np.ptp(s['port_V'])>.01
        assert snapshot([.01]*3,[0]*3)['delta_V']>snapshot([0,.01,0],[0]*3)['delta_V']>0

    def test_native_freeze(self):
        import json, tempfile
        from pathlib import Path
        from reconstruction.triad import emit, digest, HERE
        freeze = json.loads((HERE/'protocols/triad_freeze.json').read_text())
        with tempfile.TemporaryDirectory() as work:
            emit(Path(work))
            for name,expected in freeze['sha256'].items():
                self.assertEqual(digest((Path(work)/name).read_bytes()),expected)
        z = [layout()[GROUP+'_'+str(i)]['position_m'][2] for i in range(3)]
        np.testing.assert_allclose(z,[.003,-.0015,-.0015])

    def test_fork_triad_loads(self):
        import json, tempfile
        from pathlib import Path
        from reconstruction.fork_triad import assemble, OUTPUT_COLUMNS
        table = {k:a for k,a in layout().items() if a['group'].endswith('fork_x')}
        with tempfile.TemporaryDirectory() as work:
            root = Path(work)
            (root/'MOUNTS.json').write_text(json.dumps(dict(table=table)))
            for key in table:
                for tag in ('S','Rp','Rm'):
                    for steps in (64,128):
                        np.savez(root/f'{tag}_{key}_{steps}.npz',time_s=np.arange(3.),
                                 values=np.zeros((3,len(OUTPUT_COLUMNS))),peaks=np.zeros((5,6)),
                                 code=0,invalid=0,world_sha256='fixture')
            assemble(root,root/'build')
            inc = (root/'build/FORK_PAIR.inc').read_text().splitlines()
            for key,a in table.items():
                bus = a['group']+'_gyro'
                self.assertIn(f'Rsum_{key} {key}_gyro_port {bus}_port 10000',inc)
                self.assertIn(f'r{key}_gyro_output {key}_gyro_port_drive {key}_gyro_port 200',inc)
                self.assertIn(f'r{key}_gyro_load {key}_gyro_port {bus}_zero 2000000',inc)
                self.assertIn(f"Rmon_{a['group']} {bus}_aqb {bus}_rail 2meg",inc)
