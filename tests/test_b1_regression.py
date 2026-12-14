"""Observer and guard counterexamples. Synthetic fixtures carry no physical qualification."""
import unittest
from unittest.mock import patch
import numpy as np

from reconstruction.b1_audit import CONTRACT, PLAN, common_kcl, assess_b1, check_trace, split_gates
from reconstruction.b1_guard import Progress, fits, GiB
from reconstruction.b1_audit import advancement, gear_diagnostic


class ObservationTests(unittest.TestCase):
    def test_multiple_bins_below_floor(self):
        t = np.linspace(0, .03, 301)
        terms = CONTRACT["common_ledger"]["terms"]["common_load"]
        v = {term["vec"]:np.zeros_like(t) for term in terms}
        v["time"] = t
        v[terms[0]["vec"]][:] = 60e-12
        r = common_kcl(v)
        self.assertGreater(r["throughput_C"], r["floor_C"])
        self.assertGreater(r["max_abs_residual_A"], 0)
        self.assertIsNone(r["normalized_peak"])
        self.assertEqual(r["normalized_status"], "BELOW_FLOOR")
        v[terms[0]["vec"]][:] *= 10
        self.assertEqual(common_kcl(v)["normalized_status"], "FAIL")

    def test_incomplete_coverage(self):
        case = PLAN["queue"][0]
        t = np.linspace(0, case["stop_s"], 150)
        for missing in ("i(@rxplus_common[i])", "v(sigma_f_load)", "v(relation_rail)"):
            v = dict.fromkeys(CONTRACT["expected"], t)
            del v[missing]
            r = assess_b1(v, case, None)
            self.assertEqual((r["integrity"], r["function"]), ("FAIL", "UNMEASURED"))

    def test_missing_window_and_partial_record(self):
        with self.assertRaisesRegex(ValueError, "Sample gap"):
            check_trace({"time":np.array([0., .1, 1.])}, 1, {"drive":(.2,.7)}, ["time"])
        with self.assertRaisesRegex(ValueError, "endpoint"):
            check_trace({"time":np.array([0., .1, .2])}, 1, {}, ["time"])

    def test_short_window_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "window"):
            check_trace({"time":np.arange(11)*1e-4}, .001, {"drive":(.0003,.00041)}, ["time"])

    def test_numerical_check_on_nonuniform_quadratic(self):
        t = np.array([0., .00001, .000025, .00003, .00007])
        c = 5e-9 + 5e-14
        vectors = {"time":t, "v(sigma_f_vm)":t*t,
                   "i(@c.xs_edge.creverse_full_sgw12f_cm[i])":2*t*5e-9,
                   "i(@c.xs_edge.cpar_reverse_full_sgw12f_vm[i])":2*t*5e-14}
        audit = gear_diagnostic(vectors, "f")
        self.assertLess(audit["bdf2_peak_C"], c*t[-1]**2*1e-12)
        self.assertGreater(audit["bdf1_peak_C"], c*t[-1]**2*.01)

    def test_advance_check(self):
        r = dict(integrity="PASS", domain={"result":"PASS"}, function="PASS",
                 original_charge="FAIL", original_failed=["positive.f.charge"],
                 common={"normalized_status":"PASS"})
        self.assertIn("REVIEW_GEAR", advancement(r))
        self.assertEqual(advancement(dict(r, function="FAIL")), "STOP")
        self.assertEqual(advancement(dict(r, domain={"result":"FAIL"})), "STOP")

    def test_charge_failure_is_retained(self):
        score = dict(checks={"positive.f.charge":False, "positive.directionally_loaded":True},
                     failed=["positive.f.charge"])
        r = split_gates(score)
        self.assertEqual((r["function"], r["original_charge"]), ("PASS", "FAIL"))

    def test_model_domain_failure_blocks_science(self):
        case = PLAN["queue"][0]
        t = np.linspace(0, case["stop_s"], 12001)
        v = dict.fromkeys(CONTRACT["expected"], np.zeros_like(t))
        v["time"] = t
        v["v(b1_nb)"] = np.full_like(t, 4.)
        score = dict(status="PASS", checks={"common.loaded_positive":True, "rest.f.charge":True},
                     failed=[])
        with patch("reconstruction.b1_audit.integrated", return_value=score):
            result = assess_b1(v, case, None)
        self.assertEqual(result["domain"]["result"], "FAIL")
        self.assertEqual(result["science"], "FAIL")


class GuardTests(unittest.TestCase):
    def test_active_short_steps(self):
        state = Progress(sim=.2)
        for i in range(1, 8):
            self.assertEqual(state.update(i*60,.2+.008*i,800000*i,50*i), "PROGRESS")

    def test_sustained_low_progress(self):
        state = Progress()
        for i in range(1, 4):
            verdict = state.update(i*30, i*.00008, i*8000, i*29)
        self.assertEqual(verdict, "REVIEW_DENSE")
        self.assertEqual(state.update(120,.01,25000,116), "PROGRESS")

    def test_buffered_writer(self):
        state = Progress()
        self.assertEqual(state.update(180, 0, 0, 150), "AWAIT_FLUSH")
        self.assertEqual(state.update(181, .001, 150, 151), "PROGRESS")
        self.assertEqual(state.update(302, .001, 150, 151), "REVIEW_IDLE")

    def test_failed_or_early_exit(self):
        self.assertEqual(Progress().update(2, 0, 0, 1, -9), "EXIT_ERROR")
        self.assertEqual(Progress().update(2, 0, 0, 1, 0), "VERIFY_FINAL_RAW")

    def test_scratch_is_not_free_memory(self):
        self.assertEqual(fits(GiB,5*GiB,8*GiB,GiB,GiB,False,True), "ARCHIVE_SPACE")
        self.assertEqual(fits(4*GiB,5*GiB,2*GiB,GiB,GiB,False,True), "MEMORY")
        self.assertEqual(fits(4*GiB,5*GiB,8*GiB,GiB,GiB,True,False), "ARCHIVE_SPACE")
        self.assertEqual(fits(4*GiB,5*GiB,8*GiB,GiB,GiB,False,True), "FITS_ESTIMATE")
