import unittest
from reconstruction.b1_full import assemble_full,CASES,network,norton_pickups
class Norton(unittest.TestCase):
    def test_ports(self):
        for case in CASES:
            base,b,meta=assemble_full(case)
            data,c,info=assemble_full(case,norton=True)
            self.assertEqual(info,meta)
            deck=data.pop('BENCH.cir').decode()
            self.assertEqual(deck.split('.tran ')[1],base.pop('BENCH.cir').decode().split('.tran ')[1])
            self.assertEqual(base,data)
            self.assertEqual(c['columns'],b['columns']-2)
            self.assertEqual(b['domain_devices'],c['domain_devices'])
            for a in ('xy_xplus','xy_xminus'):
                self.assertIn(f'B{a}_norton relation_mid {a}_tap I={{(v({a}_sensed)*0.1*v({a}_vsrc)/3)/200.0}}',deck)
                self.assertIn(f'R{a}_shunt {a}_tap relation_mid 200.0',deck)
                self.assertNotIn(a+'_emf',deck)
    def test_extra_consumer(self):
        cards,_,names=network(.01)
        with self.assertRaises(ValueError):norton_pickups(cards+['Rextra xy_xplus_emf 0 1k'],names)
