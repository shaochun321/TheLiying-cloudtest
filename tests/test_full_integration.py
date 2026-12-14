"""Protect the dual-site boundary and the correction mode without invoking ngspice."""
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from reconstruction.__main__ import build
from reconstruction.b1_full import assemble_full
from reconstruction.full_integration import physical_ports, prepare_full, runtime


class FullIntegration(unittest.TestCase):
    def test_reference_and_signal_are_distinct(self):
        data, _, spec = assemble_full("positive")
        deck = data["BENCH.cir"]
        bad = deck.replace(b"N_B1_xplus_signal space_minus xy_xplus_port ",
                           b"N_B1_xplus_signal space_minus xy_xplus_hist ")
        with self.assertRaisesRegex(ValueError, "Differential path reference"):
            physical_ports(bad, spec["geometry"])

    def test_window_drift(self):
        data, binding, spec = assemble_full("mixed")
        spec["window"] = dict(spec["window"], mixed=(0.36, 0.70))
        with patch("reconstruction.full_integration.assemble_full", return_value=(data, binding, spec)):
            with self.assertRaisesRegex(ValueError, "protocol mismatch"):
                prepare_full("full-mixed")

    def test_exported_backend_isolation_and_tamper(self):
        with tempfile.TemporaryDirectory() as temp:
            dest = Path(temp) / "build"
            build(["full-negative", "full-positive"], dest)
            folder = dest / "full-negative"
            argv, env = runtime(folder, {"B1_SHADOW_ONLY":"0", "TG3_KCL209_HP":"wrong"})
            self.assertNotIn("B1_SHADOW_ONLY", env)
            self.assertEqual(env["TG3_KCL209_HP"], "xy_xminus_tap")
            self.assertEqual(Path(argv[0]), (dest / "backend/ngspice").resolve())
            act = folder / "ACTUATION.inc"
            original = act.read_bytes()
            act.write_bytes((dest / "full-positive/ACTUATION.inc").read_bytes())
            with self.assertRaisesRegex(ValueError, "Runtime input"):
                runtime(folder, {})
            act.write_bytes(original)
            config = folder / "BACKEND.json"
            record = json.loads(config.read_bytes())
            record["unset"] = []
            config.write_text(json.dumps(record))
            with self.assertRaisesRegex(ValueError, "Backend settings"):
                runtime(folder, {})
