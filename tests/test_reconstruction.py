"""Mutation tests for the static integration boundary. No native execution."""
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

import numpy as np

from reconstruction import compose
from reconstruction.__main__ import build
from reconstruction.verify import prepare, validate, inspect


class FrozenAssembly(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cases = compose.read_json("cases.json")
        cls.payload, cls.bindings, cls.info = prepare("b1-common")
        cls.text = cls.payload["BENCH.cir"].decode()

    def test_complete_reproduction(self):
        self.assertEqual(len(self.cases), 8)
        for name in self.cases:
            with self.subTest(case=name):
                self.assertEqual(prepare(name)[2]["verification"], "STATIC_MATCH")
        self.assertFalse(any(n.split(".")[0] in {"nexus_v1", "tss", "governance", "legacy"}
                             for n in sys.modules))

    def test_common_and_differential_have_different_inputs(self):
        pins = self.bindings["xg_xy_xplus"]["ports"]
        self.assertEqual(pins["reverse_front_x_s"], "xy_xplus_port")
        self.assertIn("E_xplus_signed xplus_drive relation_mid xy_xplus_p_at xy_xplus_n_at", self.text)
        self.assertIn("N_B1_xplus_signal space_minus xy_xplus_port ", self.text)
        self.assertNotIn("theta_core", self.text)
        self.assertIn("theta_core", prepare("paired-plane")[2]["structure"]["cells"])

    def test_same_wiring_when_changing_actuation(self):
        other = prepare("b1-negative")[0]
        self.assertEqual(self.payload["BENCH.cir"], other["BENCH.cir"])
        self.assertNotEqual(self.payload["ACTUATION.inc"], other["ACTUATION.inc"])
        self.assertEqual(self.info["structure"]["canonical_columns_including_time"], 168)
        self.assertEqual(self.info["structure"]["missing_terminal_currents"], 21)

    def test_swapped_pins(self):
        swapped = self.text.replace("N_B1_xplus_signal space_minus xy_xplus_port",
                                    "N_B1_xplus_signal space_minus xy_xplus_zero")
        with self.assertRaisesRegex(ValueError, "terminal mismatch"):
            inspect(swapped, "b1")

    def test_observation_loss(self):
        with self.assertRaisesRegex(ValueError, "observation mismatch"):
            inspect(self.text.replace("@rxplus_common[i]", ""), "b1")

    def test_ledger_sign(self):
        with self.assertRaisesRegex(ValueError, "polarity"):
            inspect(self.text.replace("rxplus_common xplus_drive common_load",
                                      "rxplus_common common_load xplus_drive"), "b1")

    def test_source_data_is_a_witness(self):
        path = compose.HERE / "inputs/positive/WORLD_3D_STATES.npz"
        with np.load(path, allow_pickle=False) as data:
            state = dict(data)
        state["alpha_rad_s2"][100, 2] += 1
        with self.assertRaisesRegex(ValueError, "projection"):
            compose.stone_actuation(state, "xy")

    def test_swapped_pwl_rejected(self):
        altered = dict(self.payload)
        altered["ACTUATION.inc"] = prepare("b1-positive")[0]["ACTUATION.inc"]
        with self.assertRaisesRegex(ValueError, "actuation"):
            validate("b1-common", "b1", altered)

    def test_factory_gap_rejected(self):
        module = compose.physical_module("inertial_frontend")
        default = module.ProofMass()
        with patch.object(module, "ProofMass", return_value=default):
            with self.assertRaisesRegex(ValueError, "bench"):
                prepare("b1-common")

    def test_export_is_new_and_atomic(self):
        with tempfile.TemporaryDirectory() as temp:
            dest = Path(temp) / "batch"
            with self.assertRaises(KeyError):
                build(["quiet-246", "invalid"], dest)
            self.assertFalse(dest.exists())
            build(["quiet-247"], dest)
            record = json.loads((dest / "INDEX.json").read_bytes())[0]
            self.assertEqual(record["spec"]["stop_s"], .01)
            with self.assertRaises(FileExistsError):
                build(["quiet-246"], dest)
            self.assertEqual(json.loads((dest / "INDEX.json").read_bytes())[0], record)


if __name__ == "__main__":
    unittest.main()
