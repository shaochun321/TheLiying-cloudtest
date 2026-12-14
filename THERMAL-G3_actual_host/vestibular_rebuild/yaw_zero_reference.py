"""Build the independent yaw candidate from a frozen, verified pilot deck."""

from decimal import Decimal
import re


BASE = Decimal("1.9")
WEAK = Decimal("0.05")
SECOND = Decimal("3.76")
ARMS = ("pn", "np", "p0", "n0", "0p", "0n", "idle")
WEAK_ARMS = {"wpn": "pn", "wnp": "np"}


def rename_arm(line, old, new):
    fields = line.split()
    prefix = "cpar_" if fields[0].startswith("cpar_") else fields[0][0]
    assert fields[0].startswith(prefix + old + "_")
    fields[0] = prefix + new + fields[0][len(prefix + old):]
    for i, word in enumerate(fields[1:], 1):
        if word.startswith(old + "_"):
            fields[i] = new + word[len(old):]
    return " ".join(fields)


def reference_arm(lines, arm, weak):
    result = []
    changes = set()
    for line in lines:
        if line.startswith(f"v{arm}_x_s "):
            name, node, ground, pwl = line.split(maxsplit=3)
            assert ground == "0" and pwl.startswith("PWL(") and pwl.endswith(")")
            fields = pwl[4:-1].split()
            points = []
            for t, v in zip(fields[::2], fields[1::2]):
                relative = Decimal(v) - BASE
                factor = WEAK if weak and Decimal(t) >= SECOND else Decimal(1)
                points.extend([t, format(relative * factor, "f")])
                assert weak or Decimal(points[-1]) + BASE == Decimal(v)
            line = f"{name} {node} yaw_vzero PWL(" + " ".join(points) + ")"
            changes.add("rate_source")
        elif line.startswith(f"n{arm}_x_am2 "):
            fields = line.split()
            assert fields[2] == f"{arm}_x_m"
            fields[2] = "yaw_vzero"
            line = " ".join(fields)
            changes.add("direction_reference")
        result.append(line)
    assert changes == {"rate_source", "direction_reference"}
    return result


def build(deck, columns):
    lines = deck.splitlines()
    starts = [next(i for i, line in enumerate(lines) if line.startswith(f"v{arm}_x_s ")) for arm in ARMS]
    parasitics = next(i for i, line in enumerate(lines) if line.startswith("cpar_"))
    options = next(i for i, line in enumerate(lines) if line.startswith(".options "))
    assert starts == sorted(starts) and parasitics < options
    ends = starts[1:] + [parasitics]
    arm_lines = dict(zip(ARMS, (lines[a:b] for a, b in zip(starts, ends))))
    front = lines[:starts[0]]
    front[0] = "* Run183 signed yaw through an independent zero-rate reference"
    front.append("vyaw_vzero yaw_vzero 0 DC 1.9")
    for arm, body in arm_lines.items():
        front.extend(reference_arm(body, arm, weak=False))
    for weak, original in WEAK_ARMS.items():
        front.extend(reference_arm([rename_arm(x, original, weak) for x in arm_lines[original]], weak, weak=True))
    front.extend(lines[parasitics:options])
    for weak, original in WEAK_ARMS.items():
        front.extend(rename_arm(x, original, weak) for x in lines[parasitics:options]
                     if x.startswith(f"cpar_{original}_"))
    saves = list(columns)
    for weak, original in WEAK_ARMS.items():
        prefix = f"v({original}_"
        saves.extend(f"v({weak}_" + x[len(prefix):] for x in columns if x.startswith(prefix))
    saves.append("v(yaw_vzero)")
    for arm in (*ARMS, *WEAK_ARMS):
        saves.extend(f"v({arm}_{node})" for node in ("x_da", "x_db", "p_e1_vm", "p_e1_h", "n_e1_vm", "n_e1_h"))
    assert saves[0] == "time" and len(set(saves)) == len(saves)
    save_lines = [".save " + " ".join(saves[i:i+16]) for i in range(1,len(saves),16)]
    cmds = [line for line in lines[options:] if not line.startswith(".save ")]
    assert cmds[0].endswith("trtol=1") and cmds.count(".tran 0.000125 7.65 0 0.000125") == 1
    names = [line.split()[0].lower() for line in front[2:] if line and not line.startswith((".", "*"))]
    assert len(set(names)) == len(names)
    assert not any(re.match(r"^[be]", name) for name in names)
    full = front + cmds[:1] + save_lines + cmds[1:]
    return "\n".join(full) + "\n", saves
