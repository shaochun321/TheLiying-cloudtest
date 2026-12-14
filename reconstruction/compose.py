"""Assemble the two circuit families from shared physical cells and separate wiring."""
from importlib import import_module
import json
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
HOST = HERE.parent / "THERMAL-G3_actual_host"
Q1 = HOST / "execution" / "thermal_g3_q1"
LIB = "c05_ekv26_typ.lib"
OSDI = "ekv26_linux.osdi"
SITES = ("xplus", "xminus")
G0_PINS = ("reverse_front_x_s reverse_front_p_op_p reverse_vsrc reverse_vdd reverse_vrest "
           "reverse_vthr reverse_por_hold reverse_front_p_op_aqb reverse_vmid reverse_sensor_zero")
BIAS_PINS = "vsrc rail rest vthr mid por reverse_iref_n"
SITE_PINS = "port p vsrc rail rest thr por aqb mid zero"


def physical_module(name):
    """Reuse the existing frontend at its original path without changing sys.path."""
    module = import_module(f"{HOST.name}.vestibular_rebuild.{name}")
    if Path(module.__file__).resolve() != HOST / "vestibular_rebuild" / (name + ".py"):
        raise ImportError("Unexpected frontend location")
    return module


def read_json(path):
    return json.loads((HERE / path).read_bytes())


def rows(path):
    return (HERE / (path + ".inc")).read_text(encoding="utf-8").splitlines()


def cell(name):
    return rows("cells/" + name)


def definitions(dual):
    taps = " reverse_front_p_op_at reverse_front_n_op_at" if dual else ""
    g0 = [".subckt g0_sensor " + G0_PINS + taps, *cell("g0_positive")]
    if dual:
        g0.extend(cell("g0_negative_extension"))
    g0.append(".ends g0_sensor")
    bias = [".subckt isolated_bias " + BIAS_PINS + (" reverse_irefp_n" if dual else ""),
            *cell("bias_body"), ".ends isolated_bias"]
    if dual:
        return [*g0, *bias, *cell("sigma_double"), *cell("load_driver"), *cell("cm_adapter")]
    return [*g0, *cell("sigma_single"), *bias, *cell("theta")]


def stone(axis, side, dual):
    front = physical_module("inertial_frontend")
    site = f"{axis}_{side}"
    ports = SITE_PINS + (" p_at n_at" if dual else "")
    pins = " ".join(f"{site}_{pin}" for pin in ports.split())
    yield f"Xg_{site} {pins} g0_sensor"
    config = read_json("cells/stone.json")
    sensor = front.ProofMass(spring_hz=config["proof_mass_frequency_Hz"],
                             gap_m=config["proof_mass_gap_m"])
    c = config["state_capacitance_F"]
    limit = config["g0_difference_limit_V"]
    gain = config["g0_small_signal_gain_V_per_m_s2"]
    yield from front.proof_mass_cards(site, site + "_input", sensor, c)
    yield f"r{site}_baseline {site}_sensed {site}_base {config['g0_baseline_tau_s']/c:.17g}"
    yield f"c{site}_baseline {site}_base 0 {c:.17g}"
    yield (f"b{site}_sensor {site}_port_drive {site}_zero V={{v({site}_vsrc)*"
           f"{limit:.17g}/3*tanh({gain/limit:.17g}*(v({site}_sensed)-v({site}_base)))}}")
    yield f"r{site}_output {site}_port_drive {site}_port {config['loaded_output_R_ohm']:.17g}"
    yield f"r{site}_load {site}_port {site}_zero {config['load_ohm']:.17g}"
    if dual:
        yield f"E_{side}_signed {side}_drive relation_mid {site}_p_at {site}_n_at 0.4"


def circuit(family, axis):
    if (family, axis) not in {("b1", "xy"), ("paired", "yaw"), ("paired", "xy")}:
        raise ValueError("Unregistered wiring")
    dual = family == "b1"
    if not dual:
        yield "* THERMAL-G3 run227 matched two-motion stone/gyro relation"
    yield f'.include "{LIB}"'
    yield from definitions(dual)
    yield '.include "ACTUATION.inc"'
    for side in SITES:
        yield from stone(axis, side, dual)
    if dual:
        yield from rows("circuits/common_load")
        yield from cell("b1_exchange")
        yield from rows("circuits/differential_load")
    else:
        for line in rows("circuits/paired"):
            yield line.replace("@axis@", axis)


def stone_actuation(states, axis):
    """Use only the body state as input. Archived site projections are witnesses."""
    front = physical_module("spatial_frontend")
    t = states["time_s"]
    if t.ndim != 1 or t[0] != 0 or not np.isfinite(t).all() or not (np.diff(t) > 0).all():
        raise ValueError("Invalid World time grid")
    body = {k: states[k] for k in ("omega_rad_s", "alpha_rad_s2", "specific_force_body_m_s2")}
    if any(v.shape != (len(t), 3) or not np.isfinite(v).all() for v in body.values()):
        raise ValueError("Invalid rigid body data")
    lines, geometry = [], {}
    for site, pos, direction in front.accelerometer_layout(read_json("cells/stone.json")["sensor_radius_m"]):
        if site not in SITES:
            continue
        sensed = front.point_specific_force(body, pos, direction)
        ref = states[f"ot_{site}_specific_force_m_s2"]
        if not np.isfinite(sensed).all() or not np.array_equal(sensed, ref):
            raise ValueError("Site projection disagrees with source: " + site)
        node = f"{axis}_{site}_input"
        geometry[site] = dict(position_m=pos.tolist(), sensitive_axis=direction.tolist(),
                              node=node, knots=len(t), end_s=float(t[-1]))
        points = [f"{a:.12g} {b:.17g}" for a, b in zip(t, sensed, strict=True)]
        lines.append(f"V{node} {node} 0 PWL(")
        lines.extend("+ " + " ".join(points[i:i+4]) for i in range(0, len(points), 4))
        lines.append("+ )")
    if tuple(geometry) != SITES:
        raise ValueError("Unexpected sensor layout")
    return ("\n".join(lines) + "\n").encode(), geometry


def assemble(spec):
    """No run numbers or expected numerical outcomes enter component construction."""
    family, axis = spec["circuit"], spec["axis"]
    lines = list(circuit(family, axis))
    protocol = rows("protocols/" + family)
    lines.extend(line.replace("@axis@", axis).replace("@stop@", f"{spec['stop_s']:g}")
                 for line in protocol)
    payload = {"BENCH.cir": ("\n".join(lines) + "\n").encode(),
               LIB: (Q1 / "models" / LIB).read_bytes(),
               OSDI: (HOST / "native" / "models" / OSDI).read_bytes()}
    folder = HERE / "inputs" / spec["input"]
    if folder.resolve().parent != HERE / "inputs":
        raise ValueError("Input outside case registry")
    if family == "b1":
        with np.load(folder / "WORLD_3D_STATES.npz", allow_pickle=False) as states:
            payload["ACTUATION.inc"], geometry = stone_actuation(states, axis)
        payload["WORLD_3D_STATES.npz"] = (folder / "WORLD_3D_STATES.npz").read_bytes()
        payload["MOTION_PROVENANCE.json"] = (folder / "MOTION_PROVENANCE.json").read_bytes()
    else:
        payload["ACTUATION.inc"] = (folder / "ACTUATION.inc").read_bytes()
        geometry = {"source": "archived stone inputs and demodulated gyro PWL"}
    return payload, geometry
