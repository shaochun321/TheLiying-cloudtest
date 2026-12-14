"""Connect the calibrated yaw afferent to the live planar RF relation."""

import re
from copy import deepcopy

from planar_relation import clone, yaw_prototypes


RATE_GAIN = 0.5
POSITIVE_RATE_OFFSET = 1.0
FINISH_S = 5.6
CASES = ("stop", "reverse", "positive")


def rename(token, old, new):
    return re.sub(r"\b(@n|cpar_|[cenrv])?" + re.escape(old),
                  lambda match: (match[1] or "") + new, token)


def rename_binding(node, old, new):
    if isinstance(node, dict):
        return {key: rename_binding(value, old, new) for key, value in node.items()}
    if isinstance(node, list):
        return [rename_binding(value, old, new) for value in node]
    return rename(node, old, new) if isinstance(node, str) else node


def change_gate(card, expected, replacement):
    name, drain, gate, rest = card.split(" ", 3)
    assert gate == expected, card
    return " ".join((name, drain, replacement, rest))


def build(brake_deck, brake_contract, yaw_deck):
    body, separator, options_tail = brake_deck.partition("\n.options ")
    assert separator
    inherited = {}
    includes = []
    for line in body.splitlines():
        if line.startswith(".include "):
            includes.append(line)
            continue
        if not line or line.startswith("*"):
            continue
        name = line.split()[0]
        assert re.fullmatch(r"(?:cpar_|[cenrv])(?:stop|reverse)_.+", name), line
        assert name not in inherited, name
        inherited[name] = line
    assert len(includes) == 1
    originals = brake_contract["cases"]
    head, parent, _, _ = yaw_prototypes(yaw_deck)
    voltage = ["time"]
    currents = []
    cs = {}
    all_cards = []
    change_log = {}
    for label in CASES:
        source = "reverse" if label == "positive" else label
        old, stem = source + "_", label + "_"
        case = rename_binding(deepcopy(originals[source]), old, stem)
        case["arms"] = {"full": case["arms"]["full"]}
        all_unmodified = {
            rename(name, old, stem): rename(line, old, stem)
            for name, line in inherited.items()
            if re.match(r"(?:cpar_|[cenrv])" + old, name)
            and not re.match(r"(?:cpar_|[cenrv])" + old + "cut_history_", name)
        }
        assert all(rename(line, stem, old) == inherited[rename(name, stem, old)]
                   for name, line in all_unmodified.items())
        case_cards = all_unmodified.copy()
        if label == "positive":
            name = f"v{stem}gyro"
            prefix, found, text = case_cards[name].partition("PWL(")
            assert found and text.endswith(")")
            raw_knots = text[:-1].split()
            assert len(raw_knots) == 2 * len(case["motion_rows"])
            encoded = []
            for row, t, w in zip(case["motion_rows"], raw_knots[::2], raw_knots[1::2]):
                assert abs(float(t) - row[0]) < 1e-10
                assert abs(float(w) - row[3]) < 1e-12
                row[3] += POSITIVE_RATE_OFFSET
                encoded.extend((t, f"{row[3]:.15g}"))
            assert min(row[3] for row in case["motion_rows"]) > 0
            case_cards[name] = prefix + found + " ".join(encoded) + ")"

        rate = stem + "rate_"
        shared = {n: rate + n for card in head for n in card.nodes if n != "0"}
        gyro = clone(head, rate) + clone(parent, rate, "pn_", shared)
        differential, = (c for c in gyro if c.name == rate + "x_am2")
        assert differential.nodes[1] == rate + "yaw_vzero"
        rate_vcvs = (f"e{rate}sensor {rate}x_s {rate}yaw_vzero "
                     f"{case['motion']['gyro']} 0 {RATE_GAIN:g}")
        case["rate"] = {key: rate + key for key in
                        ("x_s", "yaw_vzero", "por_hold", "vdd",
                         "p_col_q", "p_op_aq", "p_op_aqb", "n_col_q", "n_op_aq")}
        case["rate_ensemble_n"] = [f"{rate}n_e{i}_q" for i in range(1, 11)]
        history_switch = f"n{stem}full_hn_sw"
        case_cards[history_switch] = change_gate(case_cards[history_switch],
                                                  case["parents"]["rear"]["nodes"]["p_op_aqb"],
                                                  case["rate"]["p_op_aqb"])
        arrival = f"n{stem}full_np_st_mp"
        case_cards[arrival] = change_gate(case_cards[arrival], case["parents"]["front"]["nodes"]["p_op_aq"],
                                          case["rate"]["n_op_aq"])
        expected = {arrival, history_switch}
        if label == "positive":
            expected.add(f"v{stem}gyro")
        assert {k for k, v in case_cards.items() if v != all_unmodified[k]} == expected

        changes = {}
        extras = []
        if label == "reverse":
            full = stem + "full_"
            full_cards = {name: line for name, line in case_cards.items()
                          if re.match(r"(?:cpar_|[cenrv])" + full, name)}
            assert full_cards and f"n{full}np_st_mh" in full_cards
            for arm in ("cut_history", "open"):
                slot = f"{stem}{arm}_"
                copied = {rename(k, full, slot): rename(v, full, slot) for k, v in full_cards.items()}
                bindings = rename_binding(case["arms"]["full"], full, slot)
                case["arms"][arm] = bindings
                if arm == "cut_history":
                    key = f"n{slot}np_st_mh"
                    history = bindings["directions"]["rf"]["theta"]["history"]
                    before = copied[key]
                    copied[key] = change_gate(before, history, "0")
                    dummy = f"n{slot}np_dummy"
                    model_and_geometry = before.split(maxsplit=5)[5]
                    copied[dummy] = f"{dummy} 0 {history} 0 0 {model_and_geometry}"
                    assert rename(copied[dummy], slot, "reverse_cut_history_cut_") == inherited[
                        "nreverse_cut_history_cut_np_dummy"]
                    changes[arm] = {"gate_before": before, "gate_after": copied[key],
                                    "matched_dummy": copied[dummy]}
                else:
                    link = copied.pop(f"r{slot}spwrt12")
                    assert link.split()[1:] == [bindings["edge"]["spws12"], bindings["edge"]["spw2"], "800000"]
                    changes[arm] = {"transport_resistor_removed": link}
                normalized = {rename(k, slot, full): rename(v, slot, full) for k, v in copied.items()}
                removed = set(full_cards) - set(normalized)
                added = set(normalized) - set(full_cards)
                modified = {k for k in full_cards.keys() & normalized.keys() if full_cards[k] != normalized[k]}
                if arm == "cut_history":
                    assert not removed and added == {f"n{full}np_dummy"} and modified == {f"n{full}np_st_mh"}
                else:
                    assert not added and not modified and removed == {f"r{full}spwrt12"}
                extras.extend(copied.values())

        nodes = [*case["power"].values(), *case["motion"].values(), *case["cupula"].values(),
                 *case["rate"].values(), *case["rate_ensemble_n"]]
        for site in case["parents"].values():
            del site["ensembles"]
            nodes.extend(site["nodes"].values())
        for bindings in case["arms"].values():
            nodes.extend(bindings["edge"].values())
            fr, rf = (bindings["directions"][order] for order in ("fr", "rf"))
            fr["sigma"] = {"q": fr["sigma"]["q"]}
            fr["theta"] = {"q": fr["theta"]["q"]}
            fr["cdir"] = {k: fr["cdir"][k] for k in ("q", "load")}
            for key in ("shunt_id", "drive_id"):
                fr.pop(key)
                currents.append(rf[key])
            for direction in (fr, rf):
                for block in ("sigma", "theta", "cdir"):
                    nodes.extend(direction[block].values())
        voltage.extend(f"v({n})" for n in nodes)
        all_cards.extend((*case_cards.values(), *extras, *(card.line() for card in gyro), rate_vcvs))
        cs[label] = case
        change_log[label] = {
            "inherited_full_cards": len(case_cards),
            "gyro_cards": len(gyro) + 1,
            "rate_input": rate_vcvs,
            "history_write_gate_before": all_unmodified[history_switch],
            "history_write_gate_after": case_cards[history_switch],
            "arrival_gate_before": all_unmodified[arrival],
            "arrival_gate_after": case_cards[arrival],
            "rate_offset_rad_s": POSITIVE_RATE_OFFSET if label == "positive" else 0.0,
            "interventions": changes,
        }
    assert all(r[:3] == p[:3] and abs(p[3] - r[3] - POSITIVE_RATE_OFFSET) < 1e-12 for r, p in
               zip(cs["reverse"]["motion_rows"], cs["positive"]["motion_rows"], strict=True))
    for axis in ("f0", "alpha"):
        r, = (line for line in all_cards if line.startswith(f"vreverse_{axis} "))
        p, = (line for line in all_cards if line.startswith(f"vpositive_{axis} "))
        assert rename(r, "reverse_", "positive_") == p
    assert len({line.split()[0] for line in all_cards}) == len(all_cards)
    pins = {n for line in all_cards for n in line.split()[1:5]}
    names = {line.split()[0] for line in all_cards}
    assert all(v[2:-1] in pins for v in voltage[1:]) and len(set(voltage)) == len(voltage)
    assert all(v[1:-4] in names for v in currents) and len(set(currents)) == len(currents)
    saves = voltage[1:] + currents
    save_cards = [".save " + " ".join(saves[i:i+10]) for i in range(0, len(saves), 10)]
    options, *tail = options_tail.splitlines()
    native_tail = [line for line in tail if not line.startswith(".save ")]
    step = brake_contract["maximum_timestep_s"]
    old_tran = f".tran {step:g} {brake_contract['finish_sim_s']:g} 0 {step:g}"
    assert native_tail.count(old_tran) == 1
    native_tail[native_tail.index(old_tran)] = f".tran {step:g} {FINISH_S:g} 0 {step:g}"
    assert "run accepted.raw" in native_tail
    deck = "\n".join(("* run187 signed yaw afferent and planar reversal confirmation",
                      *includes, *all_cards, ".options " + options, *save_cards, *native_tail, ""))
    return deck, cs, voltage, currents, {"device_cards": len(all_cards), "changes": change_log}
