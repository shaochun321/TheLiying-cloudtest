"""Reproduce the historical measurements while keeping their original scopes."""
import json
import re

import numpy as np

from .b1_audit import (PLAN, CONTRACT, LIMITS, check_trace, common_kcl, gear_diagnostic,
                       integrated, ledger, split_gates, startup)
from .b1_score import charge_check
from .compose import HERE, HOST
from .native_archive import load_raw, restore
from .verify import digest, require, prepare

BATCH = "thermal-g3-adapter-batch235-240-20261211"
QUIET = "b1_recovery_20261212"


def read(path):
    return json.loads(path.read_bytes())


def check_files(base):
    for rel, expected in PLAN["files"].items():
        require(digest((base / rel).read_bytes()) == expected, f"Source mismatch {rel}")
    require(digest((HOST / "native/bin/ngspice").read_bytes()) == PLAN["backend_sha256"],
            "Solver identity mismatch")


def replay_quiet(root, n, reference):
    folder = root / f"run-{n}"
    payload, _, metadata = prepare(f"quiet-{n}")
    for fn in ("BENCH.cir", "ACTUATION.inc", "c05_ekv26_typ.lib", "ekv26_linux.osdi"):
        require((folder / fn).read_bytes() == payload[fn], "Quiet configuration drift " + fn)
    raw = load_raw(folder / "accepted.raw")
    op = load_raw(folder / "READY_OP.raw", op=True)
    t = raw["time"]
    check_trace(raw, metadata["spec"]["stop_s"], {}, CONTRACT["expected"])
    require(set(raw) == set(CONTRACT["expected"]), "Unexpected quiet columns")
    identity = read(folder / "RAW_IDENTITY.json")
    require(len(t) == identity["rows"] and digest((folder / "accepted.raw").read_bytes()) ==
            identity["sha256"], "Quiet RAW identity mismatch")
    gate = startup(op, raw)
    domain = ledger.model_domain(raw, CONTRACT["domain_devices"])
    require(domain["covered"] == domain["total"] and domain["result"] == "PASS", "Model domain")
    intersection, i, j = np.intersect1d(t, reference["time"], return_indices=True)
    require(len(intersection) > 1 and set(reference) <= set(raw), "Insufficient shared data")
    mismatches = [k for k in reference if raw[k][i].tobytes() != reference[k][j].tobytes()]
    require(not mismatches, "Quiet reference drift")
    common = common_kcl(raw)
    prior = read(folder / "CHARGE_AND_ENERGY_AUDIT.json")
    for key in ("throughput_C", "max_abs_residual_A", "integral_abs_C"):
        require(common[key] == prior["common"][key], "Common node drift " + key)
    require(common["normalized_status"] == prior["common"]["normalized_kcl_applicability"],
            "Normalization applicability")
    mid = raw["v(relation_mid)"]
    arms = {}
    for d in "fr":
        q = raw[f"v(sigma_{d}_q)"] > 0.5 * raw["v(relation_rail)"]
        delta = raw[f"v(sigma_{d}_load)"] - mid
        cap = charge_check(raw, "xs_edge", d, (0, np.nextafter(t[-1], np.inf)), LIMITS)
        peak = float(np.max(abs(delta)))
        require(cap == prior["sigma"][d]["membrane_charge"] and cap["status"] == "PASS",
                "Membrane charge mismatch")
        require(not q.any() and peak < LIMITS["minimum_load_response_V"], "Activity at rest")
        arms[d] = dict(load_peak_V=peak, charge=cap, gear=gear_diagnostic(raw, d))
    require(np.max(abs(raw["v(common_load)"] - mid)) < LIMITS["minimum_load_response_V"],
            "Common activity at rest")
    counts = re.findall(r"^Accepted timepoints\s*=\s*(\d+)", (folder / "ngspice.log").read_text(), re.M)
    require(counts and int(counts[-1]) == len(t), "Native point count")
    for lo, hi in ((.0001, .0005), (.0005, t[-1])):
        if hi <= lo:
            continue
        dt = np.diff(t[(t >= lo) & (t <= hi)])
        require(len(dt) >= 2 and np.median(dt) >= 1e-6 and np.mean(dt < 1e-7) < .5,
                "Sustained dense quiet segment")
    return dict(scope="QUIET_RAW_REPLAY", rows=len(t), columns=len(raw), last_s=float(t[-1]),
                common=common, arms=arms, matched_time_points=len(i), matched_columns=len(reference),
                op_gates=gate["passed_gates"], origin_max_V=gate["origin_max_V"], domain=domain, raw_sha256=identity["sha256"],
                full_science="UNMEASURED")


def charge_from_summary(science):
    """Apply the original charge limits to recorded integrals, including the recovery exclusion."""
    errors = {}
    for name, win in science["windows"].items():
        if name == "recovery":
            continue
        errors[name + ".common_charge"] = max(win["common_charge_error_C"],win["common_integrated_KCL_C"])
        for arm in "fr":
            errors[f"{name}.{arm}.charge"] = win["sigma"][arm]["membrane_charge"]["error_C"]
    require(all(np.isfinite(v) and v >= 0 for v in errors.values()), "Invalid stored integral")
    verdict = {k: v <= LIMITS["membrane_capacitor_audit_C"] for k, v in errors.items()}
    require(all(science["checks"][k] == value for k, value in verdict.items()), "Charge drift")
    return errors


def replay_motion(batch, case, restored=None):
    n = case["history"]
    folder = batch / f"run-{n}"
    record = read(folder / "RECOVERED_RESULT.json")
    identity = read(folder / "archive/RAW_IDENTITY.json")
    require(identity["reconstructed_raw_sha256"] == record["raw_identity"]["reconstructed_raw_sha256"],
            "Historical RAW identity")
    expected = record["science"]
    errors = charge_from_summary(expected)
    world = folder / "WORLD_3D_STATES.npz"
    require(world.read_bytes() == (HERE / "inputs" / case["case"] / world.name).read_bytes(),
            "Historical World mismatch")
    require(set(case["window"]) == set(expected["windows"]), "Phase mismatch")
    result = dict(recorded_failures=expected["failed"], expected_raw_sha256=identity["reconstructed_raw_sha256"],
                  historical_integrals_C=errors)
    pack = folder / "native-columns.zstpack.segment-000"
    if not pack.exists() and restored:
        pack = restored / folder.name / pack.name
    if not pack.exists():
        require((folder / "RAW_LOCATION.json").is_file(),
                f"Run {n} needs --restored with {folder.name}/native-columns.zstpack.segment-000")
        location = read(folder / "RAW_LOCATION.json")
        require(location["raw_sha256"] == result["expected_raw_sha256"], "Released RAW mismatch")
        require(location["status"] == "COS_PARTS_ONLY_LOCAL_RELEASED", "Unknown pack status")
        return dict(**result, scope="STORED_INTEGRALS_ONLY", raw_replay="UNMEASURED",
                    remote_parts=len(location["pack"]["parts"]))
    vectors = restore(folder / "archive", pack)
    check_trace(vectors, case["stop_s"], case["window"], ["time"])
    score = integrated(vectors, case, world)
    require(score == expected, "Historical score drift " + str(n))
    return dict(**result, scope="ORIGINAL_NATIVE_RAW", raw_replay="MATCH",
                rows=len(vectors["time"]), columns=len(vectors), last_s=float(vectors["time"][-1]),
                measurements=score, gates=split_gates(score),
                gear={d:gear_diagnostic(vectors,d) for d in "fr"})


def replay(base, restored=None):
    check_files(base)
    ref = base / QUIET / "kit/ref"
    archive = ref / "quiet/archive"
    reference = restore(archive, archive / "native-columns.zstpack")
    with np.load(ref / "prior/run242_selected_native.npz", allow_pickle=False) as data:
        t = data["time"]
        steps = np.diff(t[t >= 0.0001])
        prefix = dict(scope="INTERRUPTED_PREFIX", rows=len(t), end_s=float(t[-1]),
                      sub_100ns_fraction=float(np.mean(steps < 1e-7)), science="UNMEASURED")
    require(t[-1] < PLAN["queue"][0]["stop_s"] and prefix["sub_100ns_fraction"] > .9,
            "Historical dense prefix")
    quiet = {n:replay_quiet(base / QUIET, n, reference) for n in (246,247)}
    motion = {case["history"]:replay_motion(base / BATCH, case, restored) for case in PLAN["queue"]}
    return dict(quiet=quiet, interrupted=prefix, reference_rows=len(reference["time"]), motion=motion)
