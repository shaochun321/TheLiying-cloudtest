import unittest
from reconstruction.stone_bench import build, TESTS
from reconstruction.stone_score import functional, overlap
import numpy as np


class BenchTests(unittest.TestCase):
    def test_variant_same_downstream(self):
        a,b=[build(k,1.15) for k in 'AB']
        self.assertEqual(a[1]['domain_devices'],b[1]['domain_devices'])
        for item in (a,b):
            self.assertEqual(item[0].count(b'\n.tran '),1)
            self.assertNotIn(b'Xg_xy_',item[0])
            self.assertEqual(len(item[1]['domain_devices']),122)
        self.assertIn(b'R_baseline_exchange xy_xplus_base xy_xminus_base',a[0])
        self.assertNotIn(b'R_baseline_exchange',b[0])
        self.assertIn(b'v(xy_xplus_tap,bridge_center)',b[0])
        self.assertEqual(b[0].count(b'_tap bridge_center 100000'),2)

    def test_withdrawal_uses_original_window(self):
        self.assertEqual(TESTS['withdraw']['windows']['positive'],(.2,.55,'forward'))
        row={'f':dict(events_s=[.24],peak_V=.1),'r':dict(events_s=[],peak_V=.009)}
        self.assertTrue(functional(row,'forward'))
        row['r']['events_s']=[.53853]
        self.assertFalse(functional(row,'forward'))
        row['r'].update(events_s=[],peak_V=.01)
        self.assertFalse(functional(row,'forward'))
        self.assertIsNone(functional(row,'observe'))

    def test_gapped_overlap(self):
        self.assertAlmostEqual(overlap(np.array([0.,.1,.4,.5,.75]),np.array([1,1,0,1,1],bool))['seconds'],.35)
