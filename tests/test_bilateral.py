"""Static and algebraic checks, including rotations absent from archived motion."""
import unittest
from tempfile import TemporaryDirectory
from pathlib import Path
import numpy as np

from reconstruction.bilateral import (SPATIAL, addresses, assembly, audit_motion, fork_input,
                                      generate, observability, project, relations, transfer)


class BilateralTests(unittest.TestCase):
    def setUp(self):
        self.table = addresses()
        # Independent pointwise basis vectors, not a trajectory or a solved experiment.
        self.w = dict(time_s=np.array([0., .1, .2]), alpha_rad_s2=np.eye(3),
                      omega_rad_s=np.zeros((3,3)), specific_force_body_m_s2=np.zeros((3,3)))

    def test_pure_angular_acceleration(self):
        v = project(self.w,self.table)
        audit_motion(self.w,self.table,v)
        np.testing.assert_allclose(v["r_stone_y"]-v["l_stone_y"],[0,0,.2])
        np.testing.assert_allclose(v["r_stone_z"]-v["l_stone_z"],[0,-.2,0])
        np.testing.assert_allclose(v["l_stone_z"][0],-.0005)
        np.testing.assert_allclose(v["r_stone_x"]-v["l_stone_x"],0)
        np.testing.assert_allclose(v["r_fork_z"][2,2],.1025)

    def test_two_axis_rotation_and_common_translation(self):
        self.w["omega_rad_s"][:] = [2,3,4]
        self.w["specific_force_body_m_s2"][:] = [1,-1,9.81]
        self.w["alpha_rad_s2"][:] = 0
        v = project(self.w,self.table)
        audit_motion(self.w,self.table,v)
        for axis, gradient in zip("xyz",[-25,6,8]):
            baseline=2*self.table["r_stone_"+axis]["position_m"][0]
            np.testing.assert_allclose(v["r_stone_"+axis]-v["l_stone_"+axis],baseline*gradient)
        np.testing.assert_allclose(v["l_fork_z"][:,9],-4)

    def test_center_matches_original_and_frame_is_proper(self):
        self.w["omega_rad_s"][:] = [2,-4,6]
        for i,axis in enumerate("xyz"):
            frame = self.table["r_fork_"+axis]["frame"]
            data = fork_input(self.w,[0,0,0],frame)
            self.assertTrue(data.flags.c_contiguous and data.dtype==np.float64)
            np.testing.assert_array_equal(data[:,1:],SPATIAL.gyro_inputs(self.w,i))
            with self.assertRaises(ValueError):
                fork_input(self.w,[0,0,0],-np.array(frame))

    def test_edges_and_shared_midpoints(self):
        edges=relations(self.table)
        self.assertEqual(len([e for e in edges if e['status']=='ASSEMBLED']),3)
        single=transfer(2,[(0,1)])
        shared=transfer(3,[(0,1),(1,2)])
        np.testing.assert_allclose(shared.sum(axis=1),1)
        np.testing.assert_allclose(shared[3:],(shared[:2]+shared[1:3])/2)
        self.assertLess(shared[1,1],single[1,1])
        self.assertGreater(shared[0,2],0)
        self.assertNotEqual(shared[3,0],shared[4,0])

    def test_geometric_blind_direction(self):
        report=observability(self.table)
        self.assertEqual(report["distributed"]["rank"],6)
        self.assertEqual(report["bilateral"]["rank"],5)
        np.testing.assert_allclose(np.array(report["bilateral"]["matrix"]) @
                                   np.array([0,0,.005,1,0,0]),0,atol=1e-14)

    def test_bad_wiring_rejected(self):
        self.table["r_stone_z"]["g0_input"]="xpair_y.xy_xplus_hist"
        with self.assertRaises(ValueError):
            assembly(self.table)

    def test_all_frozen_motions(self):
        with TemporaryDirectory() as path:
            meta=generate(Path(path))
            self.assertEqual(len(meta["cases"]),5)
            coverage=meta["historical_coverage"]
            if coverage.get("status") != "NOT_AVAILABLE":
                self.assertEqual(coverage["motion"],38)
                self.assertEqual(coverage["including_quiet"],40)
                self.assertEqual(sum(len(x) for x in coverage["legacy_failures_with_gear_pC"].values()),6)
            for name in meta["cases"]:
                pwl=(Path(path)/(name+"-stone.inc")).read_text()
                self.assertEqual(pwl.count(" PWL("),6)
                self.assertNotIn("demod",pwl)
                with np.load(Path(path)/(name+".npz")) as f:
                    self.assertEqual(len(f.files),13)
                    self.assertEqual(f["l_fork_y"].shape,(len(f["time_s"]),10))
            deck=(Path(path)/"BILATERAL.inc").read_text()
            self.assertNotIn(".tran",deck)
            self.assertNotIn(".control",deck)
            self.assertEqual(deck.count("Xpair_"),3)
