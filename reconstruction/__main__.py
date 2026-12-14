"""One local entry point for portable builds. Never starts ngspice."""
import argparse
import json
from pathlib import Path
import tempfile
import shutil

from .compose import read_json
from .verify import digest, prepare, require


def encode(data):
    return (json.dumps(data, ensure_ascii=False, indent=2, allow_nan=False) + "\n").encode()


def export(name, out):
    payload, bindings, result = prepare(name)
    if out is not None:
        payload["PORT_BINDINGS.json"] = encode(bindings)
        if result["spec"]["circuit"] == "b1":
            payload["OBSERVATION_CONTRACT.json"] = encode(read_json("protocols/b1_observations.json"))
        for file, data in payload.items():
            dest = out / file
            dest.write_bytes(data)
            require(digest(dest.read_bytes()) == digest(data), f"Write mismatch: {dest}")
        (out / "BUILD.json").write_bytes(encode(result))
    return result


def build(names, out):
    # Publish only a complete new tree. No update mode for existing runs.
    if out.exists() or out.is_symlink():
        raise FileExistsError(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=out.parent) as temp:
        staging = Path(temp) / "build"
        staging.mkdir()
        results = []
        for name in names:
            folder = staging / name
            folder.mkdir()
            results.append(export(name, folder))
        if any(r["spec"]["circuit"] == "full" for r in results):
            from .full_integration import BACKEND, runtime
            shutil.copytree(BACKEND, staging / "backend")
            # Some ZIP extractors discard the executable bit.
            binary = staging / "backend" / "ngspice"
            binary.chmod(binary.stat().st_mode | 0o100)
            for result in results:
                if result["spec"]["circuit"] == "full":
                    runtime(staging / result["name"], {})
        (staging / "INDEX.json").write_bytes(encode(results))
        if out.exists() or out.is_symlink():
            raise FileExistsError(out)
        staging.rename(out)
    return results


def main():
    registry = read_json("cases.json")
    require(set(registry) == set(read_json("origins.json")) == set(read_json("frozen.json")["cases"]),
            "Incomplete frozen case registry")
    from .full_integration import registry as full_registry
    integrated = full_registry()
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    commands.add_parser("list")
    triads = commands.add_parser("build-triads")
    triads.add_argument("--mechanics", type=Path, required=True)
    triads.add_argument("--out", type=Path, required=True)
    commands.add_parser("bilateral").add_argument("--out",type=Path,required=True)
    full = commands.add_parser("build-full")
    full.add_argument("--out",type=Path,required=True)
    replay = commands.add_parser("regress-full")
    replay.add_argument("--evidence", type=Path, required=True)
    replay.add_argument("--out", type=Path, required=True)
    regression = commands.add_parser("regress")
    regression.add_argument("--evidence", type=Path, required=True)
    regression.add_argument("--restored", type=Path)
    regression.add_argument("--out", type=Path, required=True)
    score = commands.add_parser("score-b1")
    score.add_argument("case", choices=["common", "positive", "negative", "mixed"])
    score.add_argument("directory", type=Path)
    for action in ("build", "verify"):
        command = commands.add_parser(action)
        command.add_argument("case", choices=["all", "full", *registry, *integrated], nargs="?", default="all")
        if action == "build":
            command.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    if args.action == "build-triads":
        from .fork_triad import build as build_triads
        build_triads(args.mechanics, args.out)
        return
    if args.action == "bilateral":
        from .bilateral import build as bilateral_build
        bilateral_build(args.out)
        return
    if args.action == "regress-full":
        from .full_regression import regress
        regress(args.evidence, args.out)
        return
    if args.action == "build-full":
        from .b1_full import export_full
        export_full(args.out)
        return
    if args.action == "regress":
        from .regression import run_suite
        run_suite(args.evidence, args.restored, args.out)
        return
    if args.action == "score-b1":
        from .regression import score_directory
        try:
            result = score_directory(args.case, args.directory)
        except (ValueError, KeyError, OSError, IndexError) as error:
            result = dict(integrity="FAIL", science="UNMEASURED", reason=str(error), disposition="STOP")
        print(encode(result).decode())
        if result["disposition"] != "ELIGIBLE_FUNCTION_ONLY":
            raise SystemExit(1)
        return
    if args.action == "list":
        for key, spec in registry.items():
            print(key, spec["circuit"], spec["stop_s"], read_json("origins.json")[key]["previous_scope"])
        for key, spec in integrated.items():
            print(key, "full", spec["stop_s"], "reference", spec["reference_run"])
        return
    names = {"all": [*registry, *integrated], "full": list(integrated)}.get(args.case, [args.case])
    results = (build(names, args.out) if args.action == "build"
               else [export(name, None) for name in names])
    for result in results:
        print(result["name"], result["verification"], result["identity"]["bench"])
    print(f"Static matches {len(results)}/{len(names)}. Native starts 0. No new science score.")


if __name__ == "__main__":
    main()
