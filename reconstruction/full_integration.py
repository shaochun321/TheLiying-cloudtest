"""Portable B1 full assembly, with frozen evidence kept outside the circuit."""
import json

from .b1_full import CASES, assemble_full
from .compose import HOST, SITES, read_json
from .verify import digest, hierarchy, require

BACKEND = HOST / "native" / "b1_klu"


def registry():
    records = read_json("protocols/full_reference.json")["cases"]
    require(set(records) == {"full-" + case for case in CASES}, "Incomplete full targets")
    return records


def backend_contract():
    reference = read_json("protocols/full_reference.json")
    data = (BACKEND / "BUILD.json").read_bytes()
    require(digest(data) == reference["backend_manifest_sha256"], "Backend manifest changed")
    meta = json.loads(data)
    for name, expected in {**meta["patches"], "ngspice": meta["sha256"]}.items():
        require(digest((BACKEND / name).read_bytes()) == expected, "Backend mismatch " + name)
    # The presence of B1_SHADOW_ONLY, even if set to '0', suppresses writeback.
    return dict(binary="../backend/ngspice", sha256=meta["sha256"],
                args=["-b", "BENCH.cir"], unset=["B1_SHADOW_ONLY"],
                env={**reference["env"], "OMP_NUM_THREADS": "1", "OPENBLAS_NUM_THREADS": "1"},
                residual_writeback=True)


def runtime(folder, inherited):
    """Resolve the solver for a future supervisor without starting a process."""
    config = backend_contract()
    require(json.loads((folder / "BACKEND.json").read_bytes()) == config, "Backend settings")
    binary = (folder / config["binary"]).resolve()
    require(digest(binary.read_bytes()) == config["sha256"], "Exported solver mismatch")
    name = json.loads((folder / "BUILD.json").read_bytes())["name"]
    for filename, expected in registry()[name]["inputs"].items():
        require(digest((folder / filename).read_bytes()) == expected, "Runtime input mismatch " + filename)
    env = {k: v for k, v in inherited.items()
           if k not in config["unset"] and not k.startswith("TG3_")}
    return [str(binary), *config["args"]], {**env, **config["env"]}


def physical_ports(deck, geometry):
    """Extract endpoints and passive values from the actual expanded circuit."""
    top, devices, _, instances = hierarchy(deck.decode().splitlines())
    sites = {}
    for site in SITES:
        a = "xy_" + site
        pins = instances["xg_" + a]["ports"]
        signal = devices[f"n_b1_{site}_signal"]
        zero = devices[f"n_b1_{site}_zero"]
        require(signal[1] == a + "_port" and zero[1] == pins["reverse_sensor_zero"],
                "Differential path reference " + site)
        require(top[f"e_{site}_signed"][2:4] ==
                [pins["reverse_front_p_op_at"], pins["reverse_front_n_op_at"]],
                "Collector polarity " + site)
        branches = [kind + a + "_" + suffix for kind, suffix in (
            ("r", "baseline"), ("c", "baseline"), ("r", "output"), ("r", "load"),
            ("b", "pickup"), ("r", "feed"), ("c", "tap"), ("r", "bridge"),
            ("b", "read"), ("r", "rdout"), ("r", "rdload"))]
        branches.extend([f"e_{site}_signed", f"r{site}_common"])
        sites[site] = dict(geometry=geometry[site], g0=pins, b1_signal_dgsb=signal,
                           b1_zero_dgsb=zero, branches={k: top[k] for k in branches})
    return dict(sites=sites, instances=instances,
                shared_load={k: top[k] for k in ("rcommon_load", "ccommon_load")},
                transduction="behavioral", units=dict(R="ohm", C="F", position="m"))


def prepare_full(name):
    ref = registry()[name]
    case = name.removeprefix("full-")
    data, structure, spec = assemble_full(case)
    hashes = {k: digest(v) for k, v in data.items()}
    require(hashes == ref["inputs"] and spec["stop_s"] == ref["stop_s"], "Full input mismatch " + name)
    require({k: list(v) for k, v in spec["window"].items()} == ref["window"]
            and spec["geometry"] == ref["geometry"], "Physical or protocol mismatch " + name)
    ports = physical_ports(data["BENCH.cir"], spec["geometry"])
    result = dict(**spec, name=name, spec=dict(**spec, circuit="full"),
                  source=dict(reference_run=ref["reference_run"]), sha256=hashes,
                  identity=dict(bench=hashes["BENCH.cir"]), verification="STATIC_MATCH",
                  new_native_runs=0, new_science="UNMEASURED")
    records = {"STRUCTURAL_PREFLIGHT.json": structure, "BACKEND.json": backend_contract(),
               "MECHANICAL_PREFLIGHT.json": dict(geometry=spec["geometry"], source=spec["input"],
                 config=read_json("cells/stone.json"), world_integrations=0,
                 motion_sha256=hashes["WORLD_3D_STATES.npz"]),
               "MOTION_PROVENANCE.json": read_json("inputs/" + spec["input"] + "/MOTION_PROVENANCE.json")}
    for file, record in records.items():
        data[file] = (json.dumps(record, indent=2, allow_nan=False) + "\n").encode()
    return data, ports, result
