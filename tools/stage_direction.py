"""Rebuild direction netlists from pinned inputs, without running a solver."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parents[1]
PIN_FILE = ROOT / "docs/TRIAD_MECHANICS_SHA256.json"
ARCHIVE_SHA256 = "8a79dd2786a62fc6f7334e2455d343eb5351c305dad3c4746fa69d64e581fdc3"


def run(*args):
    subprocess.run([sys.executable, "-B", "-m", "reconstruction", *args],
                   cwd=ROOT, check=True)


def stage(dest, archive):
    if dest.exists() or dest.is_symlink():
        raise ValueError(f"Choose a new output directory: {dest}")
    if archive is None:
        run("build", "--out", str(dest))
        return
    with archive.open("rb") as stream:
        if hashlib.file_digest(stream, "sha256").hexdigest() != ARCHIVE_SHA256:
            raise ValueError("Mechanical archive SHA-256 mismatch.")
    expected = json.loads(PIN_FILE.read_bytes())
    # Extract only names independently attested by the original build.
    with tempfile.TemporaryDirectory() as work, zipfile.ZipFile(archive) as source:
        mechanics = Path(work)
        for name, digest in expected.items():
            if Path(name).name != name or source.namelist().count(name) != 1:
                raise ValueError(f"Invalid or duplicate archive member: {name}")
            data = source.read(name)
            if hashlib.sha256(data).hexdigest() != digest:
                raise ValueError(f"Mechanical input SHA-256 mismatch: {name}")
            (mechanics / name).write_bytes(data)
        run("build", "--out", str(dest / "baseline"))
        run("build-triads", "--mechanics", str(mechanics), "--out", str(dest / "triads"))
    print(f"Verified {len(expected)} mechanical inputs; no native solves.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--mechanics-zip", type=Path, help="Original TRIAD_FORK_TRAJECTORIES.zip")
    args = parser.parse_args()
    stage(args.out.resolve(), args.mechanics_zip)


if __name__ == "__main__":
    main()
