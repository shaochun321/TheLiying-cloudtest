"""Frozen JOINT_ZX B interface. Run with the repository on PYTHONPATH.
These are identity checks for the current design, not general acceptance
criteria for a new interface. No solver, archive edits or network access.
"""
import unittest
from reconstruction.joint_zx import circuit
from reconstruction.verify import hierarchy


Z_FAULTS = (
    ('_p z_positive 200k', '_aqb z_positive 200k', 2),
    ('xy_xplus_p z_positive 200k', 'xy_xminus_p z_positive 200k', 1),
    ('xy_xminus_p z_positive 200k', 'xy_xminus_p z_positive 20k', 1),
    ('Csum z_positive 0 100n','Csum z_positive 0 10n',1),
    ('Rr_mon_p xy_xplus_p 0 2e6','Rr_mon_p xy_xplus_p 0 2e5',1)
)


class ZInterface(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cards = circuit()[0]

    def check_interface(self, cards):
        top, mos, _, instances = hierarchy(cards)
        for side, site in [('r', 'xplus'), ('l', 'xminus')]:
            bus = 'xy_' + site
            source = instances['xg_' + bus]
            self.assertEqual(source['cell'], 'g0_sensor')
            p = source['ports']['reverse_front_p_op_p']
            self.assertEqual(p, bus + '_p')
            self.assertEqual(source['ports']['reverse_front_p_op_aqb'], bus + '_aqb')
            self.assertEqual(top['rpositive_' + side], [p, 'z_positive', '200k'])
            self.assertEqual(top['r' + side + '_mon_p'], [p, '0', '2e6'])
            self.assertEqual(top['c' + side + '_mon_p'], [p, '0', '5e-14'])
        self.assertEqual(top['rsum_zero'], ['z_positive', '0', '100k'])
        self.assertEqual(top['csum'], ['z_positive', '0', '100n'])
        self.assertEqual({key for key, v in top.items()
                          if key.startswith(('r','c')) and 'z_positive' in v[:2]},
                         {'rpositive_l','rpositive_r','rsum_zero','csum'})
        self.assertEqual({key for key, pins in mos.items() if pins[1]=='z_positive'},
                         {f'xtheta_{side}_{arm}.nreverse_full_pn_st_mp'
                          for side in ('r','l') for arm in ('both','stone')})

    def test_frozen_interface(self):
        self.check_interface(self.cards)

    def test_reject_accidental_changes(self):
        # Only alter in-memory copies of text. Never simulate a changed netlist.
        self.assertEqual(len(set(Z_FAULTS)), 5)
        for old, new, count in Z_FAULTS:
            with self.subTest(change=new):
                self.assertEqual(sum(c.count(old) for c in self.cards), count)
                with self.assertRaises(AssertionError):
                    self.check_interface([c.replace(old, new) for c in self.cards])


if __name__ == '__main__':
    unittest.main(verbosity=2)
