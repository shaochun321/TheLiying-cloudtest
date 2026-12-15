"""Stage the frozen thermal chain on a Linux host. Never starts ngspice or grants launch permission."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import platform
import shutil
import stat
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
HOST = ROOT / "THERMAL-G3_actual_host"
Q1 = Path("execution/thermal_g3_q1")
V1_LEDGER = Path("execution/thermal_g3_v1/results/analysis_ledger.jsonl")
OLD_FREEZE = "6d0bec4bd1b68ebf60ad5f2240d16227738c13263348880aa0eeab0551b21d48"
OLD_LEDGER = "2723fdb7a38ce500f909bacdc698dd5045515318a67209b275e2d1d077f95fa9"
ASSETS = {
    "THERMAL_G3_NGSPICE": Path("native/bin/ngspice"),
    "THERMAL_G3_OSDI": Path("native/models/ekv26_linux.osdi"),
    "THERMAL_G3_MODEL_LIB": Q1 / "models/c05_ekv26_typ.lib",
}


def sha(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def match(path, expected):
    if sha(path) != expected:
        raise ValueError(f"SHA-256 mismatch: {path}")


def restore_crlf(path, expected):
    original = path.read_bytes()
    if hashlib.sha256(original).hexdigest() == expected:
        return original
    restored = original.replace(b"\r\n", b"\n").replace(b"\n", b"\r\n")
    if hashlib.sha256(restored).hexdigest() != expected:
        raise ValueError(f"Original bytes cannot be recovered: {path}")
    return restored


def run(q1, *args):
    env = {k: v for k, v in os.environ.items()
           if not k.startswith(("THERMAL_G3_", "PYTHON"))}
    subprocess.run([sys.executable, "-B", *args], cwd=q1, env=env, check=True)


def stage(dest, seal):
    if platform.system() != "Linux" or platform.machine() not in ("x86_64", "AMD64"):
        raise ValueError("The fixed thermal backend requires Linux x86-64.")
    if dest.is_relative_to(ROOT) or dest.exists() or dest.is_symlink():
        raise ValueError("Choose a new directory outside the repository.")
    original = HOST / Q1
    old_path = original / "FREEZE_Q1R.json"
    match(old_path, OLD_FREEZE)
    freeze = json.loads(old_path.read_bytes())
    log = "selfcheck_run.txt"
    original_log = restore_crlf(original / log, freeze["pinned_sha256"][log])
    original_ledger = restore_crlf(HOST / V1_LEDGER, OLD_LEDGER)
    for name, expected in freeze["pinned_sha256"].items():
        if name != log:
            match(original / name, expected)
    for name, rel in ASSETS.items():
        match(HOST / rel, freeze["external_sha256"][name]["sha256"])
    if any((original / rel).exists() for rel in (
            "prereg/LAUNCH_PERMISSION.json", "results/STOPPED",
            "results/q1_ledger.jsonl", "results/verdicts.jsonl", "results/verdicts")):
        raise ValueError("Source contains active execution state. Use the existing run's handoff.")

    dest.mkdir(parents=True, exist_ok=False)
    q1 = dest / Q1
    shutil.copytree(original, q1, ignore=shutil.ignore_patterns("__pycache__"))
    ledger = dest / V1_LEDGER
    ledger.parent.mkdir(parents=True)
    ledger.write_bytes(original_ledger)
    (q1 / log).write_bytes(original_log)
    match(ledger, OLD_LEDGER)
    match(q1 / log, freeze["pinned_sha256"][log])
    (q1 / "FREEZE_Q1R.json").rename(q1 / f"FREEZE_Q1R_original_{OLD_FREEZE[:8]}.json")
    runtime = q1 / "host_assets"
    runtime.mkdir()
    ngspice = runtime / "ngspice"
    osdi = runtime / "ekv26_linux.osdi"
    for key, target in (("THERMAL_G3_NGSPICE", ngspice), ("THERMAL_G3_OSDI", osdi)):
        shutil.copy2(HOST / ASSETS[key], target)
        match(target, freeze["external_sha256"][key]["sha256"])
    ngspice.chmod(ngspice.stat().st_mode | stat.S_IXUSR)
    run(q1, "tools/register_backend.py", "--platform", "linux-x64",
        "--ngspice", str(ngspice), "--osdi", str(osdi), "--ngspice-version", "ngspice-47")
    # Keep compiler/source provenance from the original registration. Only the
    # installation paths, not the backend objects or their provenance, moved.
    old_reg = json.loads((original / "prereg/backend_registration.json").read_bytes())
    reg_path = q1 / "prereg/backend_registration.json"
    reg = json.loads(reg_path.read_bytes())
    reg["osdi_build"] = old_reg["osdi_build"]
    # Config understands relative registrations; this avoids stale bind paths.
    for row in reg["assets"].values():
        row["path"] = Path(row["path"]).relative_to(q1).as_posix()
    reg_path.write_text(json.dumps(reg, indent=1) + "\n", encoding="utf-8")
    run(q1, "tools/static_check.py")
    run(q1, "-c", "from runtime.coordinator import Coordinator; "
        "c=Coordinator(); c.inherited(); print('sealed development ledger accepted')")
    if seal:
        run(q1, "tools/selfcheck_all.py")
        run(q1, "tools/write_freeze.py")
        new_path = q1 / "FREEZE_Q1R.json"
        try:
            new = json.loads(new_path.read_bytes())
            if new["status"] != "FROZEN_AWAITING_LAUNCH":
                raise ValueError(f"New host freeze is not ready: {new['not_ready_reasons']}")
            immutable = ("schema", "contract", "candidate", "decks", "case_sizes")
            if any(new[key] != freeze[key] for key in immutable):
                raise ValueError("Host freeze changed a scientific deck or experiment contract.")
            if {k: v["sha256"] for k, v in new["external_sha256"].items()} != {
                    k: v["sha256"] for k, v in freeze["external_sha256"].items()}:
                raise ValueError("Host freeze changed the frozen backend bytes.")
            run(q1, "-c", "from runtime.coordinator import Coordinator, Refused\n"
                "try: Coordinator().check_contract('qualification')\n"
                "except Refused as e:\n"
                " if str(e) != 'no launch permission (prereg/LAUNCH_PERMISSION.json)': raise\n"
                "else: raise RuntimeError('Unexpected launch readiness')\n"
                "print('Strict host contract passed up to the expected authorization gate')")
        except Exception:
            if new_path.exists():
                new_path.rename(q1 / "FREEZE_Q1R_rejected.json")
            raise
        print("Host freeze:", sha(new_path))
    print("No native solve. No launch permission. Do not start a fresh activity ledger.")
    print("To continue the existing round, recover and reconcile its authoritative Q1 activity")
    print("ledger, verdicts and stop/budget state independently before any authorized launch.")
    print(q1)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--seal", action="store_true", help="Run synthetic selfchecks and write a new host freeze.")
    args = parser.parse_args()
    stage(args.out.resolve(), args.seal)


if __name__ == "__main__":
    main()
