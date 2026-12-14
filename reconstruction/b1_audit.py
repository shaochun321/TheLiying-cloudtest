"""Read-only assessment of accepted points. Raw currents always come from native columns."""
from importlib import import_module

import numpy as np

from .compose import HOST, physical_module, read_json
from .b1_score import score_integrated
from .verify import require

ledger = import_module(f"{HOST.name}.execution.thermal_g3_q1.observers.ledger_q1r")
PLAN = read_json("protocols/b1_regression.json")
CONTRACT = read_json("protocols/b1_observations.json")
LIMITS = PLAN["limits"]


def check_trace(vectors, stop, windows, columns):
    missing = set(columns) - set(vectors)
    require(not missing, f"Missing required columns {sorted(missing)}")
    t = vectors["time"]
    require(len(t) >= 3 and t[0] == 0 and abs(t[-1] - stop) <= 1e-10, "Incomplete endpoint")
    require(np.all(np.diff(t) > 0), "Non-monotone trace")
    require(np.max(np.diff(t)) <= 125e-6 + 1e-10, "Sample gap exceeds frozen TMAX")
    for name, a in vectors.items():
        require(a.shape == t.shape and np.isfinite(a).all(), "Invalid vector " + name)
    for name, (start, end) in windows.items():
        require(0 <= start < end <= stop and np.count_nonzero((t >= start) & (t < end)) >= 3,
                "Incomplete window " + name)


def common_kcl(vectors):
    t = vectors["time"]
    terms = CONTRACT["common_ledger"]["terms"]["common_load"]
    currents = np.array([term["sign"] * vectors[term["vec"]] for term in terms])
    residual = currents.sum(axis=0)
    throughput = np.abs(currents).sum(axis=0)
    edges = np.arange(t[0], t[-1] + ledger.BIN_S, ledger.BIN_S)
    ratios = []
    eligible = 0
    for start, end in zip(edges[:-1], edges[1:], strict=True):
        a = np.searchsorted(t, start)
        b = np.searchsorted(t, end, side="right")
        if b - a < 2:
            continue
        eligible += 1
        q = float(np.trapezoid(throughput[a:b], t[a:b]))
        if q >= ledger.Q_FLOOR:
            ratios.append(abs(float(np.trapezoid(residual[a:b], t[a:b]))) / q)
    result = dict(throughput_C=float(np.trapezoid(throughput, t)),
                  max_abs_residual_A=float(np.max(abs(residual))),
                  integral_abs_C=float(np.trapezoid(abs(residual), t)),
                  signed_C=float(np.trapezoid(residual, t)), eligible_bins=eligible,
                  valid_bins=len(ratios), floor_C=ledger.Q_FLOOR, bin_s=ledger.BIN_S,
                  normalized_peak=None, normalized_p99=None,
                  normalized_status="BELOW_FLOOR" if eligible else "UNMEASURED")
    if ratios:
        p99 = float(np.percentile(ratios, 99))
        ok = max(ratios) <= ledger.KCL_PEAK and p99 <= ledger.KCL_P99
        result.update(normalized_status="PASS" if ok else "FAIL",
                      normalized_peak=max(ratios), normalized_p99=p99)
    return result


def gear_diagnostic(vectors, side):
    """Compare native I*dt to the capacitor charge terms for two possible Gear orders."""
    dt = np.diff(vectors["time"])
    dq = (5e-9 + 5e-14) * np.diff(vectors[f"v(sigma_{side}_vm)"])
    current = (vectors[f"i(@c.xs_edge.creverse_full_sgw12{side}_cm[i])"] +
               vectors[f"i(@c.xs_edge.cpar_reverse_full_sgw12{side}_vm[i])"])
    ratio = dt[1:] / dt[:-1]
    observed = current[2:] * dt[1:]
    first = dq[1:]
    second = first + ratio / (1 + ratio) * (first - ratio * dq[:-1])
    err1, err2 = abs(observed - first), abs(observed - second)
    return dict(order_trace="UNMEASURED", tested_steps=len(observed),
                bdf1_peak_C=float(err1.max()), bdf2_peak_C=float(err2.max()),
                min_of_two_peak_C=float(np.minimum(err1, err2).max()),
                min_of_two_abs_sum_C=float(np.minimum(err1, err2).sum()),
                first_step_bdf1_error_C=float(abs(current[1] * dt[0] - dq[0])))


def split_gates(score):
    charge = [k for k in score["checks"] if k.endswith((".charge", ".common_charge"))]
    function = [k for k in score["checks"] if k not in charge]
    def verdict(keys):
        if not keys:
            return "UNMEASURED"
        return "PASS" if all(score["checks"][k] for k in keys) else "FAIL"
    return dict(function=verdict(function), original_charge=verdict(charge),
                original_failed=score["failed"])


def integrated(vectors, case, world):
    spec = dict(label=case["case"], phases=case["window"])
    config = read_json("cells/stone.json")
    mechanics = physical_module("inertial_frontend").ProofMass(
        gap_m=config["proof_mass_gap_m"], spring_hz=config["proof_mass_frequency_Hz"])
    return score_integrated(vectors, spec, world, LIMITS, mechanics)


def assess_b1(vectors, case, world):
    """Caller binds the source, OP and solver log. Outputs confer no automatic launch rights."""
    try:
        check_trace(vectors, case["stop_s"], case["window"], CONTRACT["expected"])
    except ValueError as exc:
        return dict(integrity="FAIL", reason=str(exc), function="UNMEASURED",
                    original_charge="UNMEASURED", science="UNMEASURED")
    domain = ledger.model_domain(vectors, CONTRACT["domain_devices"])
    require(domain["covered"] == domain["total"], "Incomplete model domain coverage")
    score = integrated(vectors, case, world)
    verdict = split_gates(score)
    failed = "FAIL" in (domain["result"], score["status"])
    energy = {}
    for branch, vsrc in (("xg_xy_xplus", "xy_xplus_vsrc"), ("xg_xy_xminus", "xy_xminus_vsrc"),
                         ("xbias_relation", "relation_vsrc")):
        power = -vectors[f"v({vsrc})"] * vectors[f"i(v.{branch}.vreverse_src)"]
        energy[branch] = float(np.trapezoid(power, vectors["time"]))
    return dict(integrity="PASS", **verdict, domain=domain, science="FAIL" if failed else "UNMEASURED",
                source_work_J=energy,
                common=common_kcl(vectors), original_score=score,
                gear={d: gear_diagnostic(vectors, d) for d in "fr"},
                unavailable_currents=CONTRACT["unavailable_currents"],
                terminal_ledger="UNMEASURED", complete_energy="UNMEASURED")


def startup(op, vectors):
    require(set(PLAN["op_gates"]) | {"warm_ready"} | set(PLAN["op_voltages"]) <= set(op),
            "Missing startup observations")
    require(all(np.isfinite(v).all() for v in op.values()), "Non-finite OP")
    require(all(op[k][0] == 1 for k in PLAN["op_gates"]) and op["warm_ready"][0] == 1,
            "OP readiness failed")
    require(all(k in vectors for k in PLAN["op_voltages"]), "Missing startup transient columns")
    origin = max(abs(float(vectors[k][0] - op[k][0])) for k in PLAN["op_voltages"])
    require(origin <= LIMITS["sensor_match_V"], "Transient origin mismatch")
    return dict(passed_gates=len(PLAN["op_gates"]), origin_max_V=origin)


def advancement(result):
    if result.get("integrity") != "PASS" or result.get("domain", {}).get("result") != "PASS":
        return "STOP"
    if result.get("function") != "PASS" or result.get("original_charge") not in {"PASS", "FAIL"}:
        return "STOP"
    if result["common"]["normalized_status"] == "FAIL":
        return "REVIEW_COMMON_KCL"
    if result["original_charge"] == "FAIL":
        if any(not k.endswith((".f.charge", ".r.charge")) for k in result["original_failed"]):
            return "REVIEW_COMMON_CHARGE"
        return "REVIEW_GEAR_BEFORE_FUNCTION_ONLY_CONTINUATION"
    return "ELIGIBLE_FUNCTION_ONLY"
