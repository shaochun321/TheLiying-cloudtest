import unittest
from reconstruction.b1_full import network,inspect_full,assemble_full,CASES
from reconstruction.verify import require
class Full(unittest.TestCase):
    def test_equal_wiring(self):
        decks=[assemble_full(case)[0]['BENCH.cir'].split(b'.tran ')[0] for case in CASES]
        self.assertEqual(len(set(decks)),1)
    def test_actual_ports(self):
        b=assemble_full('quiet')[1]
        self.assertEqual(b['total_mos'],1664)
        self.assertEqual(len(b['domain_devices']),134)
        for side in ['xplus','xminus']:
            prefix='xy_'+side
            pins=b['bindings']['xg_'+prefix]['ports']
            self.assertEqual(pins['reverse_front_x_s'],prefix+'_hist')
            for pol in 'pn':
                for i in range(1,11):
                    self.assertIn(f'v(xg_{prefix}.reverse_front_{pol}_e{i}_q)',b['expected'])
    def test_faults(self):
        lines,o,e=network(.01)
        for before,after in [('Xg_xy_xplus xy_xplus_hist','Xg_xy_xplus xy_xplus_port'),
          ('Xload_r sigma_r_recb','Xload_r sigma_f_recb'),('v(xy_xplus_hist_drive)','v(xy_xplus_hist)'),
          ('rxplus_common xplus_drive','rxplus_common xminus_drive'),
          ('Rxy_xplus_bridge xy_xplus_tap bridge_center','Rxy_xplus_bridge xy_xplus_tap 0')]:
            with self.subTest(before=before):
                bad=[x.replace(before,after) for x in lines]
                self.assertNotEqual(bad,lines)
                with self.assertRaises(ValueError):inspect_full(bad,o,e)
        with self.assertRaises(ValueError):inspect_full(['Rxy_xplus_avg xy_xplus_hist xy_xplus_avg 2meg']+lines,o,e)

