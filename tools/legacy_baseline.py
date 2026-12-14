"""Run each historical suite in a separate Python process, never invoking a native solver."""
from pathlib import Path
import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time

ROOT = Path(__file__).resolve().parents[1]
# September reference labels. Known failures remain failures.
KNOWN = {"C2 HC output_range", "C3 Aff frequency"}
PYTEST = ["-m", "pytest", "-p", "no:cacheprovider", "-q", "--tb=short"]
SUITES = {
    "pair": ["-m", "tss.tests.test_version_pairing"],
    "vital": PYTEST + ["tests/test_vital_oscillator.py"],
    "quick": ["tests/quick_regression_vital.py"],
    "governance": PYTEST + ["nexus_v1/tests/test_governance.py"],
    "contracts": ["nexus_v1/run_contracts.py"],
    "variant": ["nexus_v1/run_variant_contracts.py"],
    "entropy": ["nexus_v1/run_audit.py"],
    "mother": ["-m", "nexus_v1.tests.test_regression"],
    "tss": PYTEST + ["tss/tests", "-m", "fast or integration"],
}

def classify(name, code, text):
    status = "ERROR" if code else "COMPLETED"
    result = {}
    if code == 124:
        return dict(status="TIMEOUT",exit_code=code)
    if name == "contracts":
        rows = re.findall(r"^\s*\[(OK|!!|--)\]\s+(.+?)\s+actual=", text, re.M)
        failures = {k for flag, k in rows if flag != "OK"}
        result.update(total=len(rows), failed=sorted(failures), additional=sorted(failures-KNOWN),
                      absent_from_current=sorted(KNOWN-failures))
        if code == 0 and len(rows) == 15:
            status = "FAIL" if failures else "PASS"
        else:
            status = "ERROR"
    elif name in ("vital","governance","tss"):
        counts = {k:int(v) for v,k in re.findall(r"(\d+) (passed|failed|skipped|deselected|errors?)\b",text)}
        result.update(counts)
        status = "FAIL" if counts.get("failed") else "PASS" if code==0 and counts.get("passed") else "ERROR"
    elif name == "quick":
        status = "COMPLETED" if not code and "1000-STEP REGRESSION OK" in text else "ERROR"
    elif name == "variant":
        m = re.search(r"GATES: (\d+)/(\d+) PASSED", text)
        if not m or code or int(m[2]) != 5:
            status = "ERROR"
        else:
            result.update(passed=int(m[1]), total=int(m[2]),
                          failed_gates=re.findall(r"^\s*FAIL (G\d+):", text, re.M))
            status = "PASS" if m[1] == m[2] else "FAIL"
    elif name == "mother":
        m = re.search(r"(\d+) passed, (\d+) failed,",text)
        if m and int(m[1]) + int(m[2]) == 21:
            result.update(passed=int(m[1]), failed=int(m[2]))
            status = "FAIL" if int(m[2]) else "ERROR" if code else "PASS"
        else:
            status = "ERROR"
    elif name=="pair":
        status = "PASS" if not code and "ALL PASS" in text else "ERROR"
    return dict(status=status,exit_code=code,**result)

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("out",type=Path)
    parser.add_argument("--only",choices=list(SUITES),nargs="+")
    args=parser.parse_args()
    if args.out.resolve().is_relative_to(ROOT / "legacy"):
        parser.error("Choose an output outside the historical source tree")
    from check_sources import verify
    provenance = verify()
    if provenance["problems"]:
        parser.error("Source mismatch: " + str(provenance["problems"]))
    args.out.mkdir(parents=True,exist_ok=False)
    env=dict(os.environ,PYTHONHASHSEED="0",PYTHONDONTWRITEBYTECODE="1",PYTEST_DISABLE_PLUGIN_AUTOLOAD="1",
             PYTHONIOENCODING="utf-8",OPENBLAS_NUM_THREADS="1")
    rows={}
    with tempfile.TemporaryDirectory() as temp:
        cwd=Path(temp)/"legacy"
        shutil.copytree(ROOT/"legacy",cwd,ignore=shutil.ignore_patterns("__pycache__",".pytest_cache"))
        selected = set(args.only or SUITES)
        if "tss" in selected:
            selected.add("pair")
        for name in SUITES:
            if name not in selected:
                continue
            if name=="tss" and rows.get("pair",{}).get("status")!="PASS":
                rows[name]={"status":"BLOCKED_PAIRING"}
            else:
                cmd=[sys.executable,"-B",*SUITES[name]]
                print("START",name,flush=True)
                start=time.monotonic()
                path=args.out/(name+".log")
                with path.open("xb") as f:
                    try:
                        code=subprocess.run(cmd,cwd=cwd,env=env,stdout=f,stderr=subprocess.STDOUT,timeout=900).returncode
                    except subprocess.TimeoutExpired:
                        code=124
                rows[name]=classify(name,code,path.read_text(errors="replace"))
                rows[name].update(elapsed_s=round(time.monotonic()-start,3),argv=cmd[1:],
                                  sha256=hashlib.sha256(path.read_bytes()).hexdigest())
            print(name,rows[name],flush=True)
            (args.out/"results.json").write_text(json.dumps(rows,indent=2)+"\n")
    return int(any(r['status'] not in ['PASS','COMPLETED'] for r in rows.values()))

if __name__=="__main__":
    sys.exit(main())
