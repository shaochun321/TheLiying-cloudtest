"""Build the planar two-site relationship bench from the run179/184 cards."""

from dataclasses import dataclass, replace
import math
import re


STARTS = (3.15, 3.76)
WIDTH = 0.35
KNOT_STEP = 0.0025
STEP = 125e-6
STOP = 7.65
RADIUS = 0.10
MASS = 1.0
INERTIA = 0.020
GAIN = 0.50
ZERO_V = 1.90
SENSE_OHM = 200_000
TRANSPORT_OHM = 800_000
ARMS = ("full", "cut_history", "open", "restored", "swap")
SITES = ("front", "rear")
DIRECTIONS = ("fr", "rf")

# A motion supplies centre side acceleration and r times angular acceleration,
# both in m/s². Signs enter the signed sensor bridge through the geometry.
MOTIONS = {
    "lateral": ((1.0, 0.0), (0.0, 0.0)),
    "yaw": ((0.0, 0.0), (1.0, 0.0)),
    "fr": ((0.5, 0.5), (0.5, -0.5)),
    "rf": ((0.5, 0.5), (-0.5, 0.5)),
}


@dataclass(frozen=True)
class Card:
    kind: str
    name: str
    nodes: tuple[str, ...]
    parameters: tuple[str, ...]

    def line(self):
        return " ".join((self.kind + self.name, *self.nodes, *self.parameters))


def cards(lines):
    for line in lines:
        if not line.startswith(("c", "n", "r", "v")):
            continue
        token, *parts = line.split()
        kind = "cpar_" if token.startswith("cpar_") else token[0]
        pin_count = 4 if kind == "n" else 2
        yield Card(kind, token[len(kind):], tuple(parts[:pin_count]), tuple(parts[pin_count:]))


def clone(source, prefix, old="", ports=None):
    ports = {"0": "0", **(ports or {})}
    return [
        replace(card, name=prefix + card.name.removeprefix(old),
                nodes=tuple(ports.get(n, prefix + n.removeprefix(old)) for n in card.nodes))
        for card in source
    ]


def lobe(t, onset):
    age = t - onset
    return (1 - math.cos(math.tau * age / WIDTH)) * 0.5 if 0 < age < WIDTH else 0.0


def stimulus(name):
    centre, lever = MOTIONS[name]
    times = sorted({0.0, STOP, *(round(onset + i * KNOT_STEP, 6)
                                for onset in STARTS for i in range(round(WIDTH / KNOT_STEP) + 1))})
    motion = []
    omega = 0.0
    for t in times:
        envelopes = [lobe(t, onset) for onset in STARTS]
        f0 = sum(v * e for v, e in zip(centre, envelopes))
        alpha = sum(v * e for v, e in zip(lever, envelopes)) / RADIUS
        if motion:
            prev_t, _, prev_alpha, _ = motion[-1]
            omega += (t - prev_t) * (prev_alpha + alpha) * 0.5
        motion.append((t, f0, alpha, omega))
    return motion


def motion_sources(prefix, waveform):
    result = []
    for name, axis in (("f0", 1), ("alpha", 2), ("gyro", 3)):
        values = " ".join(f"{r[0]:.10g} {r[axis]:.15g}" for r in waveform)
        node = prefix + name
        result.append(f"v{node} {node} 0 PWL({values})")
    for site, sign in zip(SITES, (1, -1)):
        stem = prefix + site
        result.append(f"e{stem}_local {stem}_accel {prefix}f0 {prefix}alpha 0 {sign * RADIUS:g}")
        result.append(f"e{stem}_transduction {stem}_x_s {prefix}yaw_vzero {stem}_accel 0 {GAIN:g}")
    return result


def replace_capacitors(source, replacements):
    """Apply only the named dynamic capacitors. Leave explicit parasitics intact."""
    updated = []
    found = set()
    changes = []
    for card in source:
        if card.kind != "c" or card.name not in replacements:
            updated.append(card)
            continue
        before, after = replacements[card.name]
        assert card.parameters == (before,), card.line()
        updated.append(replace(card, parameters=(after,)))
        changes.append(dict(device="c" + card.name, before_F=float(before), after_F=float(after)))
        found.add(card.name)
    assert found == set(replacements), sorted(set(replacements) - found)
    return updated, changes


def sigma_prototype(source):
    tail = r"(?:spw[34]|spws23|spws34|spwi[34]_.*)"
    selected = [c for c in source if not any(re.fullmatch(tail, n) for n in c.nodes)]
    changes = {"spwc1": ("1e-07", "5e-9"), "spwc2": ("1e-07", "5e-9")}
    for direction in ("f", "r"):
        stem = f"sgw12{direction}_"
        changes.update({stem + k: v for k, v in (
            ("cm", ("1e-07", "5e-9")), ("hc", ("2.1e-09", "1.05e-10")),
            ("rc", ("1e-07", "5e-9")), ("op_tc", ("1e-07", "5e-9")),
            ("op_dc", ("3.3e-07", "1.65e-8")),
        )})
    assert any(c.name == "spwrs12" and c.parameters == ("200000",) for c in selected)
    assert any(c.name == "spwcs12" and c.parameters == ("1e-12",) for c in selected)
    updated, tuning = replace_capacitors(selected, changes)
    return updated, tuning, [c.kind + c.name for c in source if c not in selected]


def cdir_prototype(source):
    selected = [c for c in source if c.name.startswith(("full_cdw", "full_agw", "full_ld", "full_load"))]
    changes = {
        "full_ldpos": ("1e-06", "1e-7"),
        "full_ldneg": ("1e-06", "1e-7"),
    }
    for direction in ("f", "r"):
        stem = f"full_cdw12{direction}_"
        changes.update({stem + k: v for k, v in (
            ("cm", ("1.5e-06", "7.5e-8")), ("hc", ("2.1e-09", "1.05e-10")),
            ("rc", ("1e-07", "5e-9")), ("op_tc", ("1e-07", "5e-9")),
            ("op_dc", ("3.3e-07", "1.65e-8")),
            ("hsf_c1", ("1e-06", "8e-8")), ("hsf_c2", ("4.7e-07", "3.76e-8")),
            ("hcf_c1", ("1e-06", "8e-8")), ("hcf_c2", ("4.7e-07", "3.76e-8")),
        )})
    return replace_capacitors(selected, changes)


def yaw_prototypes(deck):
    source = deck.split(".options ", 1)[0].splitlines()
    head = list(cards(source[:next(i for i, line in enumerate(source) if line.startswith("vpn_x_s "))]))
    common = {n for c in head for n in c.nodes}
    all_cards = list(cards(source))
    head.extend(c for c in all_cards if c.kind == "cpar_" and c.name in common)
    parent = [c for c in all_cards if c.name.startswith(("pn_x_", "pn_p_", "pn_n_"))
              and not (c.kind == "v" and c.name == "pn_x_s")]
    theta = [c for c in all_cards if c.name.startswith(("pn_hp", "pn_hn", "pn_pn_", "pn_np_"))]
    cut = [c for c in all_cards if c.name.startswith(("pn_cut_hp", "pn_cut_hn", "pn_cut_pn_", "pn_cut_np_"))]
    assert len({c.kind + c.name for c in parent}) == len(parent)
    assert any(c.name == "yaw_vzero" and c.parameters == ("DC", str(ZERO_V)) for c in head)
    return head, parent, theta, cut


def arm_cards(base, name, globals_, parent, theta, sigma, cdir):
    prefix = f"{base}{name}_"
    cut = name == "cut_history"
    th = prefix + ("cut_" if cut else "")
    front, rear = (parent[p]["prefix"] for p in SITES)
    theta_ports = {
        **globals_,
        "pn_p_op_aq": front + "p_op_aq", "pn_p_op_aqb": front + "p_op_aqb",
        "pn_n_op_aq": rear + "p_op_aq", "pn_n_op_aqb": rear + "p_op_aqb",
    }
    rows = clone(theta, prefix, "pn_", theta_ports)
    for site, local, opposite in (("pn", front, rear), ("np", rear, front)):
        by_name = {c.name: c for c in rows}
        assert by_name[th + site + "_st_mp"].nodes[1] == opposite + "p_op_aq"
        history = th + ("hp" if site == "pn" else "hn")
        read_gate = by_name[th + site + "_st_mh"].nodes[1]
        assert read_gate == ("0" if cut else history)
        assert by_name[history + "_sw"].nodes[1] == local + "p_op_aqb"
        assert by_name[history + "_c1"].parameters == ("8e-8",)
        assert by_name[history + "_c2"].parameters == ("3.76e-8",)
    sense_p, sense_m = (("spws12", "spw1") if name == "swap" else ("spw1", "spws12"))
    sigma_ports = {**globals_, "gw1_op_aqb": front + "p_op_aqb", "gw2_op_aqb": rear + "p_op_aqb",
                   "sense_plus": prefix + sense_p, "sense_minus": prefix + sense_m}
    rows.extend(clone(sigma, prefix, ports=sigma_ports))
    if name != "open":
        rows.append(Card("r", prefix + "spwrt12", (prefix + "spws12", prefix + "spw2"),
                         (str(TRANSPORT_OHM),)))
    cdir_ports = {**globals_, "thw12f_op_aq": th + "pn_op_aq", "thw12r_op_aq": th + "np_op_aq"}
    rows.extend(clone(cdir, prefix, "full_", cdir_ports))
    probes = {"edge": {k: prefix + k for k in ("spw1", "spws12", "spw2")},
              "sense_inputs": [prefix + sense_p, prefix + sense_m], "directions": {}}
    for order, d, td, hist, sign in (("fr", "f", "pn", "hp", "pos"), ("rf", "r", "np", "hn", "neg")):
        s = prefix + "sgw12" + d
        c = prefix + "cdw12" + d
        t = th + td
        probes["directions"][order] = {
            "sigma": {k: s + "_" + k for k in ("q", "op_aqb", "vm")},
            "theta": {**{k: t + "_" + k for k in ("q", "op_aq", "vm", "h")}, "history": th + hist},
            "cdir": {**{k: c + "_" + k for k in ("hs", "hc", "hcg", "vm", "q")},
                     "load": prefix + "load_" + sign},
            "shunt_id": f"@n{c}_kp[id]",
            "drive_id": f"@n{c}_rm_mo[id]",
        }
    return rows, probes


def build(yaw_deck, sigma_deck, warm_deck, model, osdi):
    head, parent, theta, cut = yaw_prototypes(yaw_deck)
    sigma, sigma_changes, removed = sigma_prototype(list(cards(sigma_deck.splitlines())))
    cdir, cdir_changes = cdir_prototype(list(cards(warm_deck.split(".options ", 1)[0].splitlines())))
    options, = (l for l in yaw_deck.splitlines() if l.startswith(".options "))
    all_rows = []
    sources = []
    cases = {}
    voltage = []
    currents = []
    for name in MOTIONS:
        prefix = name + "_"
        waveform = stimulus(name)
        sources.extend(motion_sources(prefix, waveform))
        all_rows.extend(clone(head, prefix))
        globals_ = {n: prefix + n for card in head for n in card.nodes if n != "0"}
        power = {k: globals_[k] for k in ("vdd", "vmid", "vrest", "por_hold", "yaw_vzero")}
        motion = {k: prefix + k for k in ("f0", "alpha", "gyro", "front_accel", "rear_accel")}
        voltage.extend((*power.values(), *motion.values()))
        parents = {}
        for site in SITES:
            stem = prefix + site + "_"
            all_rows.extend(clone(parent, stem, "pn_", globals_))
            nodes = {k: stem + k for k in ("x_s", "p_col_q", "p_op_aq", "p_op_aqb", "n_col_q", "n_op_aq")}
            ensembles = [f"{stem}p_e{i}_q" for i in range(1, 11)]
            voltage.extend(nodes.values())
            voltage.extend(ensembles)
            parents[site] = {"prefix": stem, "nodes": nodes, "ensembles": ensembles}
        arms = {}
        for arm in (ARMS if name in DIRECTIONS else ("full",)):
            rows, probes = arm_cards(prefix, arm, globals_, parents, cut if arm == "cut_history" else theta, sigma, cdir)
            all_rows.extend(rows)
            arms[arm] = probes
            voltage.extend(probes["edge"].values())
            for d in probes["directions"].values():
                for block in ("sigma", "theta", "cdir"):
                    voltage.extend(d[block].values())
                currents.append(d["shunt_id"])
                if arm in ("full", "swap"):
                    currents.append(d["drive_id"])
        cases[name] = dict(power=power, motion=motion, parents=parents, arms=arms, motion_rows=waveform)
    assert len(voltage) == len(set(voltage))
    assert len(currents) == len(set(currents))
    names = {c.kind + c.name for c in all_rows}
    assert len(names) == len(all_rows)
    assert all(v[1:-4] in names for v in currents)
    extra_nodes = {n for line in sources for n in line.split()[1:3]}
    driven_nodes = {n for card in all_rows for n in card.nodes} | extra_nodes
    assert set(voltage) <= driven_nodes
    assert not names.intersection(line.split()[0] for line in sources)
    columns = ["time", *(f"v({n})" for n in voltage)]
    saved = [*columns[1:], *currents]
    save = [".save " + " ".join(saved[i:i+10]) for i in range(0, len(saved), 10)]
    deck = "\n".join(("* run185 planar inertial relation bench",
                      f'.include "{model}"', *sources, *(c.line() for c in all_rows), options, *save,
                      f".tran {STEP:.9g} {STOP:g} 0 {STEP:.9g}", ".control", f"pre_osdi {osdi}",
                      "set num_threads=1", "set filetype=binary", "run accepted.raw", "rusage all",
                      "quit", ".endc", ".end", ""))
    topology = dict(device_cards=len(all_rows)+len(sources), signed_G0_instances=len(MOTIONS)*len(SITES)*2,
                    relationship_replicas=sum(len(row["arms"]) for row in cases.values()),
                    same_supply_within_each_motion=True, independent_power_and_state_between_motions=True,
                    run184_Theta_template_devices=len(theta), run184_cut_Theta_template_devices=len(cut),
                    run184_per_station_transducer_and_G0_devices=len(parent),
                    sigma_removed_tail_cards=removed, sigma_capacitor_changes=sigma_changes,
                    cdir_capacitor_changes=cdir_changes)
    return deck, cases, columns, currents, topology
