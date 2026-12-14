"""Re-score the six archived dual-site cases. No native solver calls."""
import hashlib
import json
import numpy as np

from .b1_full import score_vectors
from .full_integration import prepare_full, registry
from .native_archive import restore
from .verify import digest, require


def read(path):
    return json.loads(path.read_bytes())


def gear_errors(vectors, orders, windows):
    """Integrate observed capacitor currents using the accepted variable-step BDF."""
    t = vectors["time"]
    require(np.array_equal(orders["time"], t[1:]), "Order trace time mismatch")
    h = orders["step"].astype(np.longdouble)
    k = orders["order"]
    require(k[0] == 1 and np.isin(k, [1, 2]).all() and (h > 0).all()
            and np.allclose(h, np.diff(t), rtol=0, atol=4*np.spacing(t[1:])), "Invalid Gear history")
    ratio = np.where(k == 2, np.r_[np.longdouble(0), h[1:] / h[:-1]], 0)
    alpha = (1 + 2 * ratio) / (1 + ratio)
    beta = ratio**2 / (1 + ratio)
    result = {}
    for side in "fr":
        branches = (f"creverse_full_sgw12{side}_cm", f"cpar_reverse_full_sgw12{side}_vm")
        current = sum(vectors[f"i(@c.xs_edge.{key}[i])"].astype(np.longdouble) for key in branches)
        q = vectors[f"v(sigma_{side}_vm)"].astype(np.longdouble) * (np.longdouble(5e-9) + np.longdouble(5e-14))
        delta = np.longdouble(0)
        charge = np.empty_like(q)
        charge[0] = q[0]
        for j in range(len(h)):
            delta = (h[j] * current[j+1] + beta[j] * delta) / alpha[j]
            charge[j+1] = charge[j] + delta
        error = charge - q
        for window, (lo, hi) in windows.items():
            selected = error[(t >= lo) & (t < hi)]
            result[f"{window}.{side}"] = float(abs(selected[-1] - selected[0]) * 1e12)
    return result


def replay(folder, name, reference):
    payload, _, meta = prepare_full(name)
    for filename, expected in {**reference["evidence"], **reference["inputs"]}.items():
        require(digest((folder / filename).read_bytes()) == expected, "Identity mismatch " + filename)
    spec = read(folder / "BUILD.json")
    require(spec["case"] == meta["case"] and spec["window"] == reference["window"]
            and spec["stop_s"] == meta["stop_s"], "Protocol mismatch")
    require(read(folder / "STRUCTURAL_PREFLIGHT.json") == json.loads(payload["STRUCTURAL_PREFLIGHT.json"]),
            "Binding mismatch")
    start = read(folder / "START.json")
    require(start["run"] == reference["reference_run"] and
            start["solver_sha256"] == json.loads(payload["BACKEND.json"])["sha256"]
            and read(folder / "RUNTIME.json")["trial_writeback"], "Wrong solver mode")
    a = folder / "archive"
    identity = read(folder / "RAW_IDENTITY.json")
    require(identity == read(a / "RAW_IDENTITY.json"), "Conflicting archive metadata")
    pack = a / "native-columns.zstpack"
    with pack.open("rb") as stream:
        require(hashlib.file_digest(stream, "sha256").hexdigest() == identity["pack_sha256"], "Pack mismatch")
    v = restore(a, pack)
    actual = score_vectors(folder, v)
    require(actual == read(folder / "SCORE.json"), "Recorded score differs " + name)
    orders = np.fromfile(folder / "accepted_order.bin", dtype=[("time","<f8"),("step","<f8"),("order","u1")])
    return dict(reference_run=start["run"], rows=actual["rows"], function=actual["function"],
                charge=actual["original_charge"], failed=actual["original"]["failed"],
                common=actual["common"]["normalized_status"], terminal_ledger=actual["terminal_ledger"],
                full_energy=actual["full_energy"], score_match=True,
                raw_sha256=identity["reconstructed_raw_sha256"],
                gear_endpoint_pC=gear_errors(v, orders, spec["window"]))


def regress(evidence, out):
    out.mkdir(parents=True, exist_ok=False)
    results = {}
    for name, reference in registry().items():
        folder = evidence / f"run-{reference['reference_run']}"
        result = replay(folder, name, reference)
        results[name] = result
        (out / (name + ".json")).write_text(json.dumps(result, indent=2, allow_nan=False))
        print(name, result["rows"], result["function"], result["charge"], flush=True)
    (out / "REPLAY.json").write_text(json.dumps(dict(native_starts=0, cases=results), indent=2))
