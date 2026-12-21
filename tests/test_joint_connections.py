"""Static checks at the assembled JOINT_ZX boundary, including the cut arms."""
import unittest

from reconstruction.joint_zx import circuit
from reconstruction.verify import hierarchy

STATIONS = (('r', 'xplus'), ('l', 'xminus'))
ARMS = ('both', 'fork', 'stone', 'neither')


def cell_cards(cards, name):
    """hierarchy resolves MOS pins but does not expand passive elements."""
    start = next(i for i, line in enumerate(cards) if line.startswith('.subckt ' + name + ' '))
    end = cards.index('.ends ' + name, start)
    return {key: args for key, *args in (line.lower().split() for line in cards[start+1:end] if line.strip())}


# Each replacement selects one specific card in the assembled text.
# Group, card, original fragment, replacement, optional subcircuit.
FAULTS = (
    ('fork', 'Xg_r_fork_x_gyro', 'r_fork_x_gyro_aqb', 'r_fork_x_gyro_p'),
    ('fork', 'Cmon_l_fork_x', '50f', '500f'),
    ('fork', 'nreverse_full_hp_sw', ' a rail ', ' b rail ', 'theta_core'),
    ('theta', 'Xbias_l_fork', 'rail_l_fork', 'rail_r_fork'),
    ('theta', 'Xtheta_r_stone', 'mid_r_stone', 'mid_r_both'),
    ('theta', 'Xtheta_l_both', 'load_l_both', 'load_r_both'),
    ('theta', 'Xtheta_l_neither', 'h2_l_neither', 'h2_l_fork'),
    ('theta', 'rreverse_full_pn_load', 'load mid', 'load rest', 'theta_core'),
    ('stone', 'Xg_xy_xplus', 'xy_xplus_hist', 'xy_xminus_hist'),
    ('stone', 'rr_r_stone_z_1_load', 'xy_xplus_zero', 'xy_xminus_zero'),
    ('stone', 'Rl_l_stone_z_2_feed', 'l_stone_z_2_tap', 'r_stone_z_2_tap'),
    ('stone', 'Bxy_xminus_read', 'xy_xminus_tap,bridge_center', 'bridge_center,xy_xminus_tap'),
    ('b1', 'N_B1_xplus_signal', 'space_minus', 'space_plus'),
    ('b1', 'N_B1_xminus_zero', 'space_minus', 'space_plus'),
    ('b1', 'N_B1_xplus_zero', 'xy_xplus_zero', 'xy_xminus_zero'),
    ('sigma', 'Xs_edge', 'sigma_f_recb sigma_r_recb', 'sigma_r_recb sigma_f_recb'),
    ('sigma', 'Xload_r', 'sigma_r_recb', 'sigma_f_recb'),
    ('common', 'E_xplus_signed', 'xy_xplus_p_at xy_xplus_n_at', 'xy_xplus_n_at xy_xplus_p_at'),
    ('common', 'rxminus_common', 'xminus_drive', 'xplus_drive'),
)


def inject(cards, device, old, new, scope=None):
    """Never edit the input. Reject stale or ambiguous fixtures before testing."""
    indexes = range(len(cards))
    if scope:
        start = next(i for i, s in enumerate(cards) if s.startswith('.subckt ' + scope + ' '))
        indexes = range(start+1, cards.index('.ends ' + scope, start))
    i, = (i for i in indexes if cards[i].startswith(device + ' '))
    if cards[i].count(old) != 1 or old == new:
        raise ValueError(f'Invalid fault fixture for {device}')
    result = list(cards)
    result[i] = cards[i].replace(old, new)
    return result


class JointConnections(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.baseline = circuit()[0]

    def bind(self, cards):
        self.cards = cards
        self.top, self.mos, _, self.instances = hierarchy(cards)

    def setUp(self):
        self.bind(self.baseline)

    def pins(self, name, cell):
        instance = self.instances[name]
        self.assertEqual(instance['cell'], cell, name)
        return instance['ports']

    def test_fork(self):
        switch = cell_cards(self.cards, 'theta_core')['nreverse_full_hp_sw']
        self.assertEqual(switch[1:5], ['a', 'rail', 'vsrc', 'pch'])
        for side, _ in STATIONS:
            base = side + '_fork_x_gyro'
            source = 'xg_' + base
            aqb = base + '_aqb'
            self.assertEqual(self.pins(source, 'fork_g0')['reverse_front_p_op_aqb'], aqb)
            for suffix in ('p', 'n'):
                inv = self.mos[source + '.nreverse_front_p_op_ab' + suffix]
                self.assertEqual(inv[:2], [aqb, source + '.reverse_front_p_op_aq'])
            self.assertEqual(self.top[f'rmon_{side}_fork_x'], [aqb, base+'_rail', '2meg'])
            self.assertEqual(self.top[f'cmon_{side}_fork_x'], [aqb, '0', '50f'])
            for arm in ARMS:
                key = side + '_' + arm
                target = 'xtheta_' + key
                gate = aqb if arm in ('both', 'fork') else 'rail_' + key
                self.assertEqual(self.pins(target, 'theta_core')['a'], gate)
                self.assertEqual(self.mos[target + '.nreverse_full_hp_sw'][1], gate)

    def test_theta(self):
        bias = cell_cards(self.cards, 'isolated_bias')
        self.assertEqual(bias['vreverse_src'], ['vsrc', '0', 'dc', '3.0'])
        self.assertEqual(bias['rreverse_int'], ['vsrc', 'rail', '1'])
        self.check_load('theta_core')
        arms = {side+'_'+arm for side, _ in STATIONS for arm in ARMS}
        self.assertEqual({name for name, inst in self.instances.items()
                          if inst['cell'] == 'theta_core'}, {'xtheta_'+k for k in arms})
        for k in sorted(arms):
            bias_pins = self.pins('xbias_'+k, 'isolated_bias')
            theta = self.pins('xtheta_'+k, 'theta_core')
            for pin, stem in [('vsrc','src'), ('rail','rail'), ('rest','rest'), ('vthr','thr'),
                              ('mid','mid'), ('por','por'), ('reverse_iref_n','iref')]:
                self.assertEqual(bias_pins[pin], stem+'_'+k)
                self.assertEqual(theta[pin], bias_pins[pin])
            self.assertEqual(bias_pins['reverse_irefp_n'], 'irefp_'+k)
            for pin in ('h1', 'h2', 'tm', 'trip', 'tq', 'load'):
                self.assertEqual(theta[pin], pin+'_'+k)
            self.assertEqual(self.mos['xtheta_'+k+'.nreverse_full_pn_st_mh'][1], 'h2_'+k)
            self.assertEqual(self.mos['xtheta_'+k+'.nreverse_full_pn_drive_cp'][0], 'load_'+k)
            # No extra top-level shunt or cross-arm branch on a private net.
            private = set(bias_pins.values()) | {theta[p] for p in ('h1','h2','tm','trip','tq','load')}
            users = {name for name, args in self.top.items() if private.intersection(args)}
            self.assertEqual(users, {'xbias_'+k, 'xtheta_'+k})

    def check_load(self, cell):
        local = cell_cards(self.cards, cell)
        for tag, value in [('r','100000'), ('c','1e-07')]:
            self.assertEqual(local[tag+'reverse_full_pn_load'], ['load', 'mid', value])

    def test_stone(self):
        for side, site in STATIONS:
            bus = 'xy_' + site
            zero = bus + '_zero'
            g0 = 'xg_' + bus
            ports = self.pins(g0, 'g0_sensor')
            self.assertEqual(ports['reverse_front_x_s'], bus+'_hist')
            self.assertEqual(ports['reverse_sensor_zero'], zero)
            self.assertEqual(self.mos[g0+'.nreverse_front_x_am1'][1], bus+'_hist')
            self.assertEqual(self.mos[g0+'.nreverse_front_x_am2'][1], zero)
            group = side+'_stone_z'
            for i in range(3):
                unit = f'{group}_{i}'
                name = side+'_'+unit
                sensor = self.top['b'+name+'_sensor']
                self.assertEqual(sensor[:2], [unit+'_hist_drive', zero])
                self.assertIn(f'v({unit}_sensed)-v({unit}_base)', sensor[2])
                self.assertEqual(self.top['r'+name+'_output'], [unit+'_hist_drive', unit+'_hist', '200'])
                self.assertEqual(self.top['r'+name+'_load'], [unit+'_hist', zero, '2000000'])
                self.assertEqual(self.top[f'r{side}_sum{i}'], [unit+'_hist', bus+'_hist', '10000'])
                pickup = self.top['b'+name+'_pickup']
                self.assertEqual(pickup[:2], [unit+'_emf', bus+'_mid'])
                self.assertIn(f'v({unit}_sensed)', pickup[2])
                self.assertEqual(self.top['r'+name+'_feed'], [unit+'_emf', unit+'_tap', '200.0'])
                self.assertEqual(self.top[f'rtap_{side}_{i}'], [unit+'_tap', bus+'_tap', '10000'])
                self.check_reader(name, unit, group+'_center', zero)
            self.check_reader(bus, bus, 'bridge_center', zero)

    def check_reader(self, name, node, center, zero):
        self.assertEqual(self.top['r'+name+'_bridge'], [node+'_tap', center, '100000.0'])
        read = self.top['b'+name+'_read']
        self.assertEqual(read[:2], [node+'_port_drive', zero])
        self.assertIn(f'v({node}_tap,{center})', read[2])
        self.assertEqual(self.top['r'+name+'_rdout'], [node+'_port_drive', node+'_port', '200.0'])
        self.assertEqual(self.top['r'+name+'_rdload'], [node+'_port', zero, '2000000.0'])

    def test_b1(self):
        for site, signal, zero in [('xplus','space_minus','space_plus'),
                                   ('xminus','space_plus','space_minus')]:
            dev = 'n_b1_' + site
            self.assertEqual(self.mos[dev+'_signal'][:2], [signal, 'xy_'+site+'_port'])
            self.assertEqual(self.mos[dev+'_zero'][:2], [zero, 'xy_'+site+'_zero'])
        pins = self.pins('xs_edge', 'sigma_pair')
        for node in ('space_plus','space_minus','space_div'):
            self.assertEqual(pins[node], node)

    def test_sigma(self):
        self.check_load('load_driver')
        edge = self.pins('xs_edge', 'sigma_pair')
        for direction in 'fr':
            line = 'sigma_'+direction+'_recb'
            self.assertEqual(edge[line], line)
            driver = 'xload_'+direction
            load = self.pins(driver, 'load_driver')
            self.assertEqual(load['trigger'], line)
            self.assertEqual(load['load'], 'sigma_'+direction+'_load')
            self.assertEqual(load['mid'], 'relation_mid')
            for suffix in ('p', 'n'):
                self.assertEqual(self.mos[f'xs_edge.nread_{direction}_3{suffix}'][0], line)
                self.assertEqual(self.mos[driver+'.nreverse_full_pn_drive_eni_'+suffix][1], line)

    def test_common(self):
        for _, site in STATIONS:
            bus = 'xy_'+site
            pins = self.pins('xg_'+bus, 'g0_sensor')
            for pol in 'pn':
                self.assertEqual(pins[f'reverse_front_{pol}_op_at'], f'{bus}_{pol}_at')
            self.assertEqual(self.top['e_'+site+'_signed'],
                             [site+'_drive','relation_mid',bus+'_p_at',bus+'_n_at','0.4'])
            self.assertEqual(self.top['r'+site+'_common'], [site+'_drive','common_load','200000'])
        self.assertEqual(self.top['rcommon_load'], ['common_load','relation_mid','100000'])
        self.assertEqual(self.top['ccommon_load'], ['common_load','relation_mid','1e-07'])

    def test_reject_miswiring(self):
        self.assertEqual(len(set(FAULTS)), 19)
        for group, *fault in FAULTS:
            with self.subTest(group=group, device=fault[0]):
                changed = inject(self.baseline, *fault)
                self.assertNotEqual(changed, self.baseline)
                self.bind(changed)
                with self.assertRaises(AssertionError):
                    getattr(self, 'test_' + group)()
