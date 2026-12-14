"""Verify the independently maintained source index. Never refresh hashes on a mismatch."""
from collections import Counter
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]


def verify(root=ROOT):
    data = json.loads((root / "docs/ASSET_INDEX.json").read_bytes())
    indexed = {**data["original_sources"], **data["project_dependencies"]}
    problems = []
    for rel, row in indexed.items():
        p = root / rel
        if not p.is_file() or hashlib.sha256(p.read_bytes()).hexdigest() != row["sha256"]:
            problems.append(rel)
    original = root / "legacy"
    for p in original.rglob("*"):
        if p.is_file() and p.suffix in {".py", ".json", ".md"} and p.relative_to(root).as_posix() not in indexed:
            problems.append("unindexed: " + p.relative_to(root).as_posix())
    host = root / "THERMAL-G3_actual_host"
    pinned = json.loads((host / "FREEZE_Q1R.json").read_bytes())["pinned_sha256"]
    q1 = Counter()
    for rel, original_hash in pinned.items():
        path = host / "execution/thermal_g3_q1" / rel
        if not path.is_file():
            problems.append("missing Q1 " + rel)
            continue
        b = path.read_bytes()
        if hashlib.sha256(b).hexdigest() == original_hash:
            q1["EXACT"] += 1
        elif hashlib.sha256(b.replace(b"\n", b"\r\n")).hexdigest() == original_hash:
            q1["CRLF_MATCH"] += 1
        else:
            problems.append("Q1 mismatch: " + rel)
    return dict(indexed_sources=len(indexed), Q1_pinned_comparison=q1, problems=problems)


if __name__ == "__main__":
    report = verify()
    print(json.dumps(report, indent=2, ensure_ascii=False))
    sys.exit(int(bool(report["problems"])))
