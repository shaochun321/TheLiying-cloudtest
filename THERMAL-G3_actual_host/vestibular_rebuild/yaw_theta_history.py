"""Rebind the yaw history write path to its same-polarity activity port."""

from decimal import Decimal

from yaw_zero_reference import ARMS, WEAK_ARMS


NOMINAL_ORDERS = {order: order for order in ("pn", "np")}
TARGET_ORDERS = NOMINAL_ORDERS | WEAK_ARMS
CAPACITANCE_RATIO = Decimal("1.6")


def build(baseline, saved_columns):
    lines = baseline.splitlines()
    options = next(i for i, line in enumerate(lines) if line.startswith(".options "))
    cards = {
        line.split(maxsplit=1)[0]: i for i, line in enumerate(lines[:options])
        if line.startswith(("n", "r", "c", "v"))
    }

    changes = []
    for arm in (*ARMS, *WEAK_ARMS):
        labels = (arm, f"{arm}_cut") if arm in TARGET_ORDERS else (arm,)
        for label in labels:
            for direction in ("p", "n"):
                history = f"{label}_h{direction}"
                switch = f"n{history}_sw"
                gate = f"{arm}_{direction}_op_aqb"
                assert f"n{arm}_{direction}_op_abp" in cards
                assert f"n{arm}_{direction}_op_abn" in cards
                fields = lines[cards[switch]].split()
                assert fields[1:6] == [history + "_sd", f"{arm}_{direction}_col_qb", "vdd", "vsrc", "pch"]
                fields[2] = gate
                changes.append({"device": switch, "field": "gate", "before": f"{arm}_{direction}_col_qb", "after": gate})
                lines[cards[switch]] = " ".join(fields)

                for suffix, node, value in (("c1", history + "_h1", "5e-8"), ("c2", history, "2.35e-8")):
                    capacitor = f"c{history}_{suffix}"
                    fields = lines[cards[capacitor]].split()
                    assert fields[1:3] == [node, "0"] and Decimal(fields[3]) == Decimal(value)
                    new_value = Decimal(value) * CAPACITANCE_RATIO
                    changes.append({"device": capacitor, "field": "capacitance_F",
                                    "before": float(fields[3]), "after": float(new_value)})
                    fields[3] = format(new_value.normalize(), "e")
                    lines[cards[capacitor]] = " ".join(fields)

    diagnostics = {}
    keep = ["v(vrest)"]
    current_saves = []
    for arm, order in TARGET_ORDERS.items():
        src, dst = order
        prefix = f"{arm}_{order}"
        cut = f"{arm}_cut_{order}"
        history = f"{arm}_h{src}"
        cut_history = f"{arm}_cut_h{src}"
        resistor = f"r{history}_rr"
        cut_resistor = f"r{cut_history}_rr"
        resistor_fields = lines[cards[resistor]].split()
        cut_fields = lines[cards[cut_resistor]].split()
        assert resistor_fields[1:3] == [history + "_sd", history + "_h1"]
        assert cut_fields[1:3] == [cut_history + "_sd", cut_history + "_h1"]
        assert float(resistor_fields[3]) == float(cut_fields[3])
        # The cut keeps its own history capacitor and gate load. Only the
        # relation stack's use of that history is removed by the original deck.
        assert lines[cards[f"n{cut}_st_mh"]].split()[2] == "0"
        assert lines[cards[f"n{prefix}_st_mh"]].split()[2] == history
        assert lines[cards[f"n{prefix}_st_mp"]].split()[2] == f"{arm}_{dst}_op_aq"
        leak = lines[cards[f"r{prefix}_rm"]].split()
        membrane = lines[cards[f"c{prefix}_cm"]].split()
        assert leak[1:3] == [prefix + "_vm", "vrest"] and membrane[1:3] == [prefix + "_vm", "0"]
        obs = {
            "history": history, "cut_history": cut_history, "writer_ohm": float(resistor_fields[3]),
            "membrane_leak_ohm": float(leak[3]), "membrane_capacitance_F": float(membrane[3]),
            "write_gate": f"{arm}_{src}_op_aqb", "source_activity": f"{arm}_{src}_op_aq",
            "arrival": f"{arm}_{dst}_op_aq", "theta": prefix, "cut_theta": cut,
            "membrane_mirror_id": f"@n{prefix}_rm_mo[id]",
            "cut_mirror_id": f"@n{cut}_rm_mo[id]",
        }
        assert lines[cards[f"n{prefix}_rm_mo"]].split()[1] == f"{prefix}_vm"
        assert lines[cards[f"n{cut}_rm_mo"]].split()[1] == f"{cut}_vm"
        current_saves.extend((obs["membrane_mirror_id"], obs["cut_mirror_id"]))
        keep.extend(f"v({node})" for node in (
            obs["write_gate"], history + "_sd", history + "_h1",
            cut_history, cut_history + "_sd", cut_history + "_h1",
            prefix + "_vm", prefix + "_h", prefix + "_mi", cut + "_vm", cut + "_h",
        ))
        diagnostics[arm] = obs

    existing = [word for line in lines[options:] if line.startswith(".save ") for word in line.split()[1:]]
    assert ["time", *existing] == saved_columns
    assert len(set(keep)) == len(keep) and not set(keep) & set(saved_columns)
    circuit_nodes = {
        node for i in cards.values()
        for node in lines[i].split()[1:(5 if lines[i].startswith("n") else 3)]
    }
    assert all(vector[2:-1] in circuit_nodes for vector in keep)
    at = next(i for i, line in enumerate(lines) if line.startswith(".tran "))
    extras = keep + current_saves
    save_lines = [".save " + " ".join(extras[i:i + 12]) for i in range(0, len(extras), 12)]
    lines[at:at] = save_lines
    assert len(changes) == len({change["device"] for change in changes})
    return "\n".join(lines) + "\n", saved_columns + keep, diagnostics, changes
