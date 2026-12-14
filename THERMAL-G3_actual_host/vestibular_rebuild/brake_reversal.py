"""Use the frozen planar FR circuit to compare stopping with further negative rotation."""

import math
import re


CASES = ("stop", "reverse")
ARMS = ("full", "cut_history")
REMOVED_ARMS = ("open", "restored", "swap")


def rebind(text, label):
    return re.sub(r"(^|@n)fr_", lambda m: m[1]+label+"_", text)


def bind(value, label):
    if isinstance(value, dict):
        return {k: bind(v, label) for k, v in value.items()}
    if isinstance(value, list):
        return [bind(v, label) for v in value]
    return rebind(value, label) if isinstance(value, str) else value


def continuation(rows, fork, width, spacing):
    """Keep the original torque knots through zero, then add one negative lobe."""
    common = [row for row in rows if row[0] <= fork]
    assert common[-1][0] == fork and abs(common[-1][3]) < 1e-12
    assert all(f0 == alpha == 0 for t, f0, alpha, _ in rows if t >= fork)
    maximum_brake = min(row[2] for row in common)
    assert maximum_brake < 0 and math.isclose(width, spacing*round(width/spacing))
    result = list(common)
    for step in range(1, round(width/spacing)+1):
        t = round(fork + step*spacing, 6)
        alpha = maximum_brake*(1-math.cos(math.tau*step*spacing/width))/2
        last_t, _, last_alpha, last_omega = result[-1]
        omega = last_omega + (t-last_t)*(last_alpha+alpha)/2
        result.append([t, 0.0, alpha, omega])
    assert result[-1][2] == 0 and result[-1][3] < 0
    return result + [[rows[-1][0], 0.0, 0.0, result[-1][3]]]


def build(deck, baseline, cupula_r, cupula_c, gyro_gain):
    original = baseline["cases"]["fr"]
    start = baseline["thresholds"]["stimulus_onsets_s"][-1]
    width = baseline["mechanics"]["lobe_s"]
    spacing = baseline["mechanics"]["pwl_spacing_s"]
    fork = round(start+width, 8)
    stop = baseline["finish_sim_s"]
    deck_body, transition, control = deck.partition("\n.options ")
    assert transition
    rows = []
    for line in deck_body.splitlines():
        name, _, content = line.partition(" ")
        match = re.fullmatch(r"(cpar_|[ecnrv])(fr_.+)", name)
        if match and not match[2].startswith(tuple("fr_"+a+"_" for a in REMOVED_ARMS)):
            rows.append((match[1], match[2], content))
    assert rows and len({kind+name for kind,name,_ in rows})==len(rows)
    motions = {
        "stop": original["motion_rows"],
        "reverse": continuation(original["motion_rows"],fork,width,spacing),
    }
    motor_cards = {"fr_f0":1,"fr_alpha":2,"fr_gyro":3}
    # The mechanical force is exactly the same in both simulations. Only the
    # prescribed torque and its time integral change after the fork.
    for name in motor_cards:
        assert sum(kind=="v" and item==name for kind,item,_ in rows)==1
    result = [line for line in deck_body.splitlines() if line.startswith(".include ")]
    assert len(result)==1
    voltage = ["time"]
    currents = []
    cases = {}
    for label in CASES:
        for kind,name,content in rows:
            target = rebind(name,label)
            if label == "reverse" and kind=="v" and name in ("fr_alpha","fr_gyro"):
                axis = motor_cards[name]
                knots = " ".join(f"{r[0]:.10g} {r[axis]:.15g}" for r in motions[label])
                content = f"{target} 0 PWL({knots})"
            else:
                # All plan-controlled voltages are literal PWL values. Rebind
                # physical terminal names and leave all other bytes intact.
                content = re.sub(r"\bfr_[a-z0-9_]+",lambda m:rebind(m[0],label),content)
            result.append(f"{kind}{target} {content}")
        source, mean = (f"{label}_cupula_{n}" for n in ("drive","mean"))
        result.extend((
            f"e{source} {source} {label}_yaw_vzero {label}_gyro 0 {gyro_gain:g}",
            f"r{label}_cupula {source} {mean} {cupula_r:g}",
            f"c{label}_cupula {mean} 0 {cupula_c:g}",
        ))
        case = bind({k:v for k,v in original.items() if k not in ("motion_rows","arms")},label)
        case["motion_rows"] = motions[label]
        case["arms"] = bind({a:original["arms"][a] for a in ARMS},label)
        case["cupula"] = {"drive":source,"mean":mean}
        cases[label] = case
        nodes = [*case["power"].values(),*case["motion"].values(),source,mean]
        for site in case["parents"].values():
            nodes.extend(site["nodes"].values())
            nodes.extend(site["ensembles"])
        for a,binding in case["arms"].items():
            nodes.extend(binding["edge"].values())
            for d in binding["directions"].values():
                for block in ("sigma","theta","cdir"):
                    nodes.extend(d[block].values())
                currents.append(d["shunt_id"])
                if a=="full":
                    currents.append(d["drive_id"])
        voltage.extend(f"v({n})" for n in nodes)
    assert len(voltage)==len(set(voltage)) and len(currents)==len(set(currents))
    names = {line.split()[0] for line in result}
    assert len(names)==len(result)
    assert all(token[1:-4] in names for token in currents)
    terminal_nodes = {n for line in result[1:] for n in line.split()[1:5]}
    assert all(token[2:-1] in terminal_nodes for token in voltage[1:])
    vectors = [*voltage[1:],*currents]
    save = [".save "+" ".join(vectors[i:i+10]) for i in range(0,len(vectors),10)]
    controls = control.splitlines()
    options = ".options "+controls[0]
    native_tail = [line for line in controls[1:] if not line.startswith(".save ")]
    assert f".tran {baseline['maximum_timestep_s']:.9g} {stop:g} 0 {baseline['maximum_timestep_s']:.9g}" in native_tail
    assert "run accepted.raw" in native_tail
    compiled = "\n".join(("* run186 matched brake, stop or continue through zero",
                           *result,options,*save,*native_tail,""))
    assert all(a==b for a,b in zip(motions["stop"][:-1], motions["reverse"]))
    return compiled,cases,voltage,currents,fork,len(result)-1
