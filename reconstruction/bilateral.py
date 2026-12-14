"""Offline bilateral vestibular assembly. No World/fork integration or native run."""
import ast
import io
import json
from itertools import combinations
from pathlib import Path
import tempfile

import numpy as np

from .b1_full import network
from .compose import HERE, HOST, G0_PINS, cell, physical_module, read_json, rows
from .stone_bench import HARDWARE
from .verify import digest, hierarchy, require

SPATIAL = physical_module("spatial_frontend")
OLD = HERE.parent / "legacy/nexus_v1/vestibular/chain.py"
AXES = np.eye(3)
# xyz in the body frame are right, anterior and superior. Legacy left
# lateral is mapped to -x. The second station mirrors positions only.
ORGANS = {"stone": ("oto_y", "oto_x", "oto_z"), "fork": ("pitch", "roll", "yaw")}
SIDES = {"r": (1, "xplus"), "l": (-1, "xminus")}
COLUMNS = ["time_s","fx","fy","fz","alpha_x","alpha_y","alpha_z","wx","wy","wz"]


def addresses():
    legacy, = [ast.literal_eval(node.value) for node in ast.parse(OLD.read_bytes()).body
               if isinstance(node, ast.AnnAssign) and getattr(node.target, "id", "") == "_SENSORY_POS"]
    radius = read_json("cells/stone.json")["sensor_radius_m"]
    table = {}
    for side, (sign, site) in SIDES.items():
        for family, organs in ORGANS.items():
            for i, organ in enumerate(organs):
                axis = "xyz"[i]
                key = f"{side}_{family}_{axis}"
                x, y, z = np.subtract(legacy[organ], legacy["oto_x"]) * .001
                pos = [sign * (radius + y), x, z]
                entry = dict(legacy=organ, position_m=pos, axis=axis, family=family,
                             side=side, return_node="0")
                if family == "stone":
                    prefix = f"xpair_{axis}"
                    address = f"{prefix}.xy_{site}"
                    entry.update(sensitive=AXES[i].tolist(), input_node=key+"_input",
                                 local=address, pickup=address+"_tap", zero=address+"_zero",
                                 supply=address+"_vsrc", center=prefix+".bridge_center",
                                 reference=prefix+".relation_mid",
                                 g0=prefix+".xg_xy_"+site, g0_input=address+"_hist",
                                 b1_input=address+"_port")
                else:
                    # Columns are orthogonal unit vectors expressed in body coordinates.
                    frame = np.column_stack((AXES[(i+1)%3], sign*AXES[(i+2)%3], sign*AXES[i]))
                    address = key+"_gyro"
                    entry.update(frame=frame.tolist(), sensitive=frame[:,2].tolist(),
                                 input_node=address+"_demod", zero=address+"_zero",
                                 supply=address+"_vsrc", g0="xg_"+address,
                                 g0_input=address+"_port", aqb=address+"_aqb")
                table[key] = entry
    return table


def fork_input(world, position, frame):
    """C contiguous [time, f, alpha, omega] in drive/sense/normal coordinates."""
    q = np.asarray(frame, dtype=float)
    require(q.shape == (3,3) and np.allclose(q.T@q, AXES, atol=1e-12, rtol=0)
            and np.linalg.det(q) > 0, "Invalid mounting rotation")
    t = world["time_s"]
    require(t.ndim == 1 and len(t) >= 2 and t[0] == 0 and np.all(np.diff(t)>0), "Time base")
    force = SPATIAL.point_specific_force(world, position, q)
    data = np.column_stack((t, force, world["alpha_rad_s2"]@q, world["omega_rad_s"]@q))
    require(data.shape == (len(t),len(COLUMNS)) and np.isfinite(data).all(), "Fork input")
    return np.ascontiguousarray(data, dtype=np.float64)


def project(world, table):
    values = {}
    for key, a in table.items():
        if a["family"] == "stone":
            values[key] = SPATIAL.point_specific_force(world, a["position_m"], a["sensitive"])
        else:
            values[key] = fork_input(world, a["position_m"], a["frame"])
    return values


def relations(table):
    edges = []
    for axis in "xyz":
        pair = [s+"_stone_"+axis for s in SIDES]
        edges.append(dict(kind="B1", endpoints=pair, status="ASSEMBLED",
                          center="xpair_"+axis+".bridge_center", outputs=[
                              axis+"_"+p for p in ("common_load","sigma_f_load","sigma_r_load")]))
        edges.append(dict(kind="opposed_rotation", endpoints=[s+"_fork_"+axis for s in SIDES],
                          status="PROPOSED", requires="signed activity and finite load"))
    # Select mechanical couplings from the tangential acceleration Jacobian,
    # never from a trajectory or a desired output. Keep dimensioned inputs separate.
    for key, a in table.items():
        if a["family"] != "stone":
            continue
        gradient = np.cross(a["position_m"], a["sensitive"])
        for i, arm in enumerate(gradient):
            if arm != 0:
                edges.append(dict(kind="local_Theta", endpoints=[key,a["side"]+"_fork_"+"xyz"[i]],
                                  body_alpha_coefficient_m=float(arm), status="PROPOSED"))
    return edges


def assembly(table):
    """Reuse the actual loaded B1 core, stripping only stimulus and run commands."""
    full, _, _ = network(.01)
    begin = full.index('.include "ACTUATION.inc"')
    end = next(i for i,s in enumerate(full) if s.startswith(".temp "))
    body = full[begin+1:end]
    outpins = ["common_load","sigma_f_load","sigma_r_load"]
    pins = ["xy_"+site+"_input" for sign,site in SIDES.values()] + outpins
    cards = ["* Candidate only. Supply external proof mass inputs and fork demodulation.",
             *full[2:begin], ".subckt stone_pair "+" ".join(pins), *body, ".ends stone_pair",
             ".subckt fork_g0 "+G0_PINS, *cell("g0_positive"), ".ends fork_g0"]
    for axis in "xyz":
        ports = [table[s+"_stone_"+axis]["input_node"] for s in SIDES]
        cards.append(f"Xpair_{axis} "+" ".join(ports+[axis+"_"+p for p in outpins])+" stone_pair")
    for key, a in table.items():
        if a["family"] == "fork":
            cards.extend(line.replace("@axis@",key).replace(" g0_sensor"," fork_g0")
                         for line in rows("circuits/paired")[:4])
    top, devices, _, instances = hierarchy(cards)
    body_top = hierarchy([*full[2:begin], *body])[0]
    for key,a in table.items():
        g0 = instances[a["g0"]]["ports"]
        require(g0["reverse_front_x_s"]==a["g0_input"] and g0["reverse_sensor_zero"]==a["zero"]
                and g0["reverse_vsrc"]==a["supply"], "G0 routing "+key)
        if a["family"] == "stone":
            prefix, local = a["local"].split(".")
            require(instances[prefix]["ports"][local+"_input"]==a["input_node"],"Stone source")
            require(body_top["r"+local+"_bridge"]==[local+"_tap","bridge_center",str(HARDWARE["average_ohm"])]
                    and body_top["r"+local+"_feed"]==[local+"_emf",local+"_tap",str(HARDWARE["pickup_output_ohm"])],
                    "Finite bridge")
            site = local.removeprefix("xy_")
            for suffix,node in (("signal","b1_input"),("zero","zero")):
                require(devices[prefix+".n_b1_"+site+"_"+suffix][1]==a[node], "B1 gate")
            for arm in "fr":
                require(instances[prefix+".xload_"+arm]["ports"]["trigger"]==prefix+".sigma_"+arm+"_recb",
                        "Load binding")
        else:
            require(g0["reverse_front_p_op_aqb"]==a["aqb"] and
                    "v("+a["input_node"]+")" in "".join(top["b"+key+"_gyro"]), "Fork source")
    return "\n".join(cards)+"\n", dict(ekv=len(devices), instances=len(instances),
            inputs=[a["input_node"] for a in table.values()], body_sha256=digest("\n".join(body).encode()))


def transfer(size, edges):
    """Linear DC tap circuit only. Solve unit sources, explicit midpoint for each edge."""
    gf = 1/HARDWARE["pickup_output_ohm"]
    ga = 1/HARDWARE["average_ohm"]
    matrix = np.zeros((size+len(edges),)*2)
    matrix[:size,:size] = gf*np.eye(size)
    for k, pair in enumerate(edges,size):
        for j in pair:
            incidence = np.eye(len(matrix))[j]-np.eye(len(matrix))[k]
            matrix += ga*np.outer(incidence,incidence)
    sources = gf*np.eye(len(matrix),size)
    solution = np.linalg.solve(matrix,sources)
    require(np.max(abs(matrix@solution-sources))<1e-15, "Passive KCL")
    return solution


def audit_motion(w, table, values):
    """Independent expansion of rigid motion. No sampled voltage enters a drive."""
    omega, alpha = w["omega_rad_s"], w["alpha_rad_s2"]
    max_err = 0.
    responses = {}
    for key, a in table.items():
        r = np.array(a["position_m"])
        f = w["specific_force_body_m_s2"] + np.cross(alpha,r)
        f += (omega@r)[:,None]*omega - (omega*omega).sum(axis=1)[:,None]*r
        data = values[key]
        if a["family"] == "stone":
            err = abs(data-f@a["sensitive"])
            responses[key] = dict(min_m_s2=float(data.min()),max_m_s2=float(data.max()))
        else:
            recovered = data[:,1:].reshape(-1,3,3)@np.array(a["frame"]).T
            err = abs(recovered-np.stack([f,alpha,omega],axis=1))
            responses[key] = dict(peak_abs_by_column=np.max(abs(data[:,1:]),axis=0).tolist(),
                                  peak_abs_mount_force_m_s2=np.max(abs(f-w["specific_force_body_m_s2"]),axis=0).tolist())
        require(np.isfinite(err).all() and err.max()<1e-12, "Projection mismatch "+key)
        max_err = max(max_err,float(err.max()))
    ox,oy,oz = omega.T
    predicted = (-(oy**2+oz**2),alpha[:,2]+ox*oy,-alpha[:,1]+ox*oz)
    for i,axis in enumerate("xyz"):
        r,l = "r_stone_"+axis,"l_stone_"+axis
        baseline = np.subtract(table[r]["position_m"],table[l]["position_m"])
        require(baseline[0]>0 and not baseline[1:].any(),"Mirror position")
        require(np.max(abs(values[r]-values[l]-baseline[0]*predicted[i]))<1e-12,"Lateral gradient")
        require(np.array_equal(values["r_fork_"+axis][:,9],-values["l_fork_"+axis][:,9]),"Opposed axis")
    return dict(max_abs_component_error_SI=max_err, responses=responses)


def gear_coverage(reference):
    path = HERE.parent/"artifacts/full-final/REPLAY.json"
    if not path.is_file():
        return dict(status="NOT_AVAILABLE",rescored=False)
    data = path.read_bytes()
    replay = json.loads(data)["cases"]
    require(set(replay)==set(reference),"Replay coverage")
    arms, failed, peaks = 0, {}, {}
    for key, baseline in reference.items():
        r = replay[key]
        expected = {p+"."+arm for p in baseline["window"] for arm in "fr"}
        gear = r["gear_endpoint_pC"]
        require(set(gear)==expected and r["reference_run"]==baseline["reference_run"]
                and r["score_match"] and np.isfinite(list(gear.values())).all(), "Gear coverage")
        peaks[key] = max(map(abs,gear.values()))
        failed[key] = {m:gear[m.removesuffix(".charge")] for m in r["failed"]}
        arms += len(gear)
    return dict(source_sha256=digest(data), including_quiet=arms, motion=arms-len(replay["full-quiet"]["gear_endpoint_pC"]),
                gear_max_abs_pC=peaks, legacy_failures_with_gear_pC=failed, rescored=False)


def observability(table):
    """Instantaneous geometry only. Assume known omega and subtract its quadratic terms."""
    radius = read_json("cells/stone.json")["sensor_radius_m"]
    def rank(positions):
        matrix = np.array([np.r_[d,np.cross(r,d)/radius] for name,r,d in positions])
        return dict(matrix=matrix.tolist(),rank=int(np.linalg.matrix_rank(matrix)),
                    singular_values=np.linalg.svd(matrix,compute_uv=False).tolist())
    stones = [(k,a["position_m"],a["sensitive"]) for k,a in table.items() if a["family"]=="stone"]
    return dict(order=[k for k,_,_ in stones], radius_m=radius, bilateral=rank(stones),
                distributed=rank(SPATIAL.accelerometer_layout(radius)))


def stone_sources(t, values, table):
    """Voltage analogy for the six proof-mass forcing inputs only."""
    lines = []
    for key,a in table.items():
        if a["family"] != "stone":
            continue
        node = a["input_node"]
        lines.append(f"V{node} {node} 0 PWL(")
        points = [f"{stamp:.12g} {x:.17g}" for stamp,x in zip(t,values[key],strict=True)]
        lines.extend("+ "+" ".join(points[i:i+4]) for i in range(0,len(points),4))
        lines.append("+ )")
    return "\n".join(lines)+"\n"


def generate(folder):
    table = addresses()
    deck, circuit = assembly(table)
    distances = [float(np.linalg.norm(np.subtract(a["position_m"],b["position_m"])))
                 for a,b in combinations(table.values(),2)]
    require(min(distances)>0 and len(set(circuit["inputs"]))==len(table)==12, "Mount collision")
    reference = read_json("protocols/full_reference.json")["cases"]
    meta = dict(addresses=table, geometry=observability(table), min_distance_m=min(distances), edges=relations(table),
                circuit=circuit, historical_coverage=gear_coverage(reference), fork_columns=COLUMNS,
                cases={}, native_starts=0, ode_integrations=0, functional_status="UNMEASURED")
    for case, ref in reference.items():
        if case=="full-quiet":
            continue  # same input as common, separate audit window
        data = (HERE/"inputs"/case.removeprefix("full-")/"WORLD_3D_STATES.npz").read_bytes()
        require(digest(data)==ref["inputs"]["WORLD_3D_STATES.npz"],"World provenance")
        with np.load(io.BytesIO(data),allow_pickle=False) as w:
            v = project(w,table)
            result = audit_motion(w,table,v)
            for s,(_,site) in SIDES.items():
                require(np.array_equal(v[s+"_stone_y"],w["ot_"+site+"_specific_force_m_s2"]), "Y baseline")
            (folder/(case+"-stone.inc")).write_text(stone_sources(w["time_s"],v,table))
            np.savez_compressed(folder/(case+".npz"),time_s=w["time_s"],**v)
            result.update(knots=len(w["time_s"]),end_s=float(w["time_s"][-1]),
                          world_sha256=digest(data), historical_y_exact=True)
            meta["cases"][case] = result
    meta["passive_fixture"] = dict(single=transfer(2,[(0,1)]).tolist(),
                                   shared=transfer(3,[(0,1),(1,2)]).tolist())
    sources = [OLD,Path(__file__),HERE/"protocols/full_reference.json",HERE/"cells/stone.json",
               HERE/"stone_bench.py",HERE/"b1_full.py",HERE/"compose.py",
               *(HOST/"vestibular_rebuild"/f for f in ("spatial_frontend.py","inertial_frontend.py",
                                                      "mems_tuning_fork.c","mems_tuning_fork_3d.c"))]
    meta["sources"] = {p.relative_to(HERE.parent).as_posix():digest(p.read_bytes()) for p in sources}
    (folder/"BILATERAL.inc").write_text(deck)
    (folder/"PREFLIGHT.json").write_text(json.dumps(meta,allow_nan=False,indent=2)+"\n")
    return meta


def build(out):
    require(not out.exists() and not out.is_symlink(),"Choose a new directory")
    out.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=out.parent) as tmp:
        stage = Path(tmp)/"build"
        stage.mkdir()
        result = generate(stage)
        stage.rename(out)
    print("Static assembly",len(result["addresses"]),"mounts,",result["circuit"]["ekv"],
          "EKV devices. No native run or integration.")
