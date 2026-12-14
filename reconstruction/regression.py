"""One offline entry for structural checks, historical evidence and previously acquired B1 traces."""
import hashlib
import io
import json
import re
import unittest


from .b1_audit import PLAN, assess_b1, startup, advancement
from .b1_guard import capacity
from .b1_replay import replay
from .compose import HERE, HOST, read_json
from .native_archive import load_raw
from .verify import digest, prepare, require


def score_directory(case_name, directory):
    case = next(row for row in PLAN["queue"] if row["case"] == case_name)
    payload, _, meta = prepare("b1-" + case_name)
    require(meta["identity"]["bench"] == case["full_deck_sha256"] and
            meta["source"]["phase_windows_s"] == case["window"], "Unexpected case")
    for filename, data in payload.items():
        require((directory / filename).read_bytes() == data, "Source mismatch " + filename)
    execution = json.loads((directory / "EXECUTION.json").read_bytes())
    require(execution["returncode"] == 0 and not execution.get("stop") and
            not execution.get("errors") and execution.get("klu"), "Execution incomplete")
    counts = json.loads((directory / "ANALYSIS_COUNTS.json").read_bytes())
    require(all(counts.get(k) == v for k,v in {"OP":1, "TRAN":1, "DC":0}.items()), "Analysis count")
    path = directory / "accepted.raw"
    identity = json.loads((directory / "RAW_IDENTITY.json").read_bytes())
    with path.open("rb") as stream:
        sha = hashlib.file_digest(stream, "sha256").hexdigest()
    require(sha == identity.get("sha256", identity.get("reconstructed_raw_sha256")), "RAW identity")
    vectors = load_raw(path)
    op = load_raw(directory / "READY_OP.raw", op=True)
    startup_check = startup(op, vectors)
    log = (directory / "ngspice.log").read_text(errors="replace")
    require("Using KLU as Direct Linear Solver" in log and
            log.count("TG3_READY_OP_ATTEMPTED") == log.count("TG3_READY_TRANSIENT_STARTED") == 1,
            "Unexpected solver log")
    accepted = re.findall(r"^Accepted timepoints\s*=\s*(\d+)", log, re.M)
    require(accepted and int(accepted[-1]) == len(vectors["time"]), "Log/RAW count mismatch")
    result = assess_b1(vectors, case, directory / "WORLD_3D_STATES.npz")
    return dict(**result, startup=startup_check, raw_sha256=sha, disposition=advancement(result))


def run_suite(base, restored, output):
    output.mkdir(parents=True, exist_ok=False)
    testlog = io.StringIO()
    loader = unittest.TestLoader()
    tests = unittest.TestSuite(loader.discover(str(HERE.parent / "tests"), pattern=target)
                               for target in ("test_reconstruction.py", "test_b1_regression.py"))
    tested = unittest.TextTestRunner(stream=testlog, verbosity=2).run(tests)
    (output / "TESTS.log").write_text(testlog.getvalue())
    require(tested.wasSuccessful(), "Regression tests failed")
    static = {name:prepare(name)[2] for name in read_json("cases.json")}
    for case in PLAN["queue"]:
        name = "b1-" + case["case"]
        require(static[name]["identity"]["bench"] == case["full_deck_sha256"], "Deck mismatch")
        require(static[name]["source"]["phase_windows_s"] == case["window"], "Window mismatch")
    report = dict(native_starts=0, static=static, tests=tested.testsRun,
                  replay=replay(base, restored), resources=capacity(output),
                  backend_sha256=PLAN["backend_sha256"], evidence_root=str(base))
    (output / "REPLAY.json").write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    print("Validated", tested.testsRun, "tests and", len(static), "frozen decks")
    for n, result in report["replay"]["motion"].items():
        print(n, result["scope"], result["recorded_failures"])
    print("Storage projections", report["resources"]["serial_retention"])
    print("New native analyses: 0")
