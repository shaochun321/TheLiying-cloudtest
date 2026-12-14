import unittest
from reconstruction.rec_bench import make_deck
from reconstruction.stone_bench import build
from reconstruction.verify import hierarchy


class ReadoutTests(unittest.TestCase):
    def test_control_is_observation_only(self):
        old=build('B',1.15)[0]
        ctrl=make_deck('aqb',1.15)[0]
        strip=lambda b:[s for s in b.splitlines() if not s.startswith(b'.save ')]
        self.assertEqual(strip(old),strip(ctrl))

    def test_loading_and_direction(self):
        deck, binding=make_deck('rec',1.60)
        _, mos, aliases, instances=hierarchy(deck.decode().splitlines())
        self.assertEqual(len(mos),134)
        for side in 'fr':
            origin='xs_edge.reverse_full_sgw12'+side+'_rec'
            for stage in range(1,4):
                name=f'xs_edge.nread_{side}_{stage}'
                p,n=mos[name+'p'],mos[name+'n']
                self.assertEqual(p[:2],n[:2])
                self.assertEqual(p[1],origin)
                self.assertEqual(p[2:],['relation_rail','relation_vsrc'])
                self.assertEqual(n[2:],['0','0'])
                origin=p[0]
                self.assertIn('v('+origin+')',binding['expected'])
            self.assertEqual(instances['xload_'+side]['ports']['trigger'],origin)
            self.assertNotEqual(origin,'sigma_'+side+'_aqb')
        frozen=build('B',1.60)[1]['domain_devices']
        for k,old in frozen.items():
            pins=[pin.replace('_aqb','_recb') for pin in old] if k.startswith('xload_') else old
            self.assertEqual(mos[k],pins)

    def test_no_branch_by_case(self):
        def physical(stop):
            return make_deck('rec',stop)[0].split(b'.tran ')[0]
        self.assertEqual(physical(1.15),physical(1.85))
