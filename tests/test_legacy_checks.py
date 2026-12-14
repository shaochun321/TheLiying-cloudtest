"""Only fixture checks. Legacy test scripts are never imported here."""
import unittest
from tools.check_sources import verify
from tools.legacy_baseline import classify


class BaselineTests(unittest.TestCase):
    def test_hashes(self):
        self.assertEqual(verify()["problems"], [])

    def test_process_success_does_not_override_gate(self):
        row = classify("variant", 0, "  FAIL G4: energy\n  GATES: 4/5 PASSED\n")
        self.assertEqual(row["status"], "FAIL")
        self.assertEqual(row["failed_gates"], ["G4"])

    def test_truncation(self):
        self.assertEqual(classify("contracts", 0, "[OK] C0 actual=x")["status"], "ERROR")
        self.assertEqual(classify("mother", 0, "1 passed, 0 failed,")["status"], "ERROR")
        self.assertEqual(classify("variant", 124, "GATES: 5/5 PASSED")["status"], "TIMEOUT")

    def test_new_failure_is_visible(self):
        raw = "[!!] changed actual=-\n" + "".join(f"[OK] {i} actual=1\n" for i in range(14))
        row = classify("contracts", 0, raw)
        self.assertEqual(row["status"], "FAIL")
        self.assertEqual(row["additional"], ["changed"])
