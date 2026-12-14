"""Static checks for the frozen dialect. No operating point, transient, or science scoring."""
from hashlib import sha256
import re
from .compose import HERE, LIB, OSDI, read_json, assemble


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def digest(data):
    return sha256(data).hexdigest()


def hierarchy(lines):
    """Resolve X instance ports and four-terminal EKV connections before comparing hashes."""
    scopes, ports = {"": {}}, {}
    scope = ""
    for line in lines:
        words = line.lower().split()
        if not words or words[0].startswith("*"):
            continue
        name = words[0]
        if name == ".control":
            break
        if name == ".subckt":
            scope = words[1]
            require(scope not in scopes, "Duplicate subcircuit " + scope)
            ports[scope] = words[2:]
            require(len(set(ports[scope])) == len(ports[scope]), "Repeated pin " + scope)
            scopes[scope] = {}
        elif name == ".ends":
            require(scope and words[1] == scope, "Mismatched .ends")
            scope = ""
        elif not name.startswith((".", "+")):
            require(name not in scopes[scope], "Duplicate instance " + name)
            scopes[scope][name] = words[1:]
    require(not scope, "Unclosed subcircuit")
    devices, aliases, instances = {}, {}, {}

    def walk(kind, prefix, binding, stack):
        def node(pin):
            return "0" if pin == "0" else binding.get(pin, prefix + pin)
        for name, args in scopes[kind].items():
            address = prefix + name
            if name.startswith("x"):
                target = args[-1]
                require(target in ports and target not in stack, "Invalid cell " + target)
                require(len(ports[target]) == len(args)-1, "Port count mismatch " + address)
                mapping = dict(zip(ports[target], map(node, args[:-1]), strict=True))
                instances[address] = {"cell": target, "ports": mapping}
                aliases.update({address + "." + k: v for k, v in mapping.items()})
                walk(target, address + ".", mapping, stack + [target])
            elif name.startswith("n"):
                devices[address] = list(map(node, args[:4]))
    walk("", "", {}, [])
    return scopes[""], devices, aliases, instances


def inspect(text, family):
    lines = text.splitlines()
    require("/workspace/" not in text and "vsense_" not in text.lower(), "Path or split node")
    require(sum(s.startswith(".tran ") for s in lines) == 1 and
            sum(s.strip() == "run accepted.raw" for s in lines) == 1, "Analysis count")
    top, devices, aliases, instances = hierarchy(lines)
    saves = [x.lower() for row in lines if row.startswith(".save ") for x in row.split()[1:]]
    def canonical(x):
        if x.startswith("@"):
            return "i(" + x + ")"
        if x.startswith("v(") and x[2:-1] in aliases:
            return f"v({aliases[x[2:-1]]})"
        return x
    columns = {canonical(x) for x in saves} | {"time"}
    result = dict(ekv_instances=len(devices), subcircuit_instances=len(instances),
                  cells=sorted({x["cell"] for x in instances.values()}),
                  saved_terms=len(saves), canonical_columns_including_time=len(columns),
                  ready_checks=len(re.findall(r"^let ready_\d+ =", text, re.M)))
    if family == "b1":
        contract = read_json("protocols/b1_observations.json")
        require(set(contract["expected"]) == columns, "B1 observation mismatch")
        require(not columns.intersection(contract["unavailable_currents"]), "False current coverage")
        bound = {n: p for n,p in devices.items() if n.startswith(("n_b1_", "np_b1_", "xs_edge.xcm."))}
        require(bound == contract["domain_devices"], "B1 or adapter terminal mismatch")
        require(all(f"v({node})" in columns for pins in bound.values() for node in pins if node != "0"),
                "Missing domain pin")
        terms = {}
        for name, args in top.items():
            if name[0] not in "rc" or "common_load" not in args[:2]:
                continue
            idx = args.index("common_load")
            kind = name[0].upper()
            terms[name] = dict(element=name, kind=kind, vec=f"i(@{name}[i])",
                               sign=1-2*idx, C=None, R=None, far=args[1-idx])
            terms[name][kind] = float(args[2])
        require(list(terms.values()) == contract["common_ledger"]["terms"]["common_load"],
                "Common RC branch, polarity, or value changed")
        require(all(t["vec"] in columns for t in terms.values()), "Missing common current")
        result.update(domain_devices=len(bound), common_branches=len(terms),
                      missing_terminal_currents=len(contract["unavailable_currents"]),
                      complete_ledger="UNMEASURED")
    return result, instances


def validate(name, family, payload):
    """Path-normalized hashes are independent references, never circuit inputs."""
    freeze = read_json("frozen.json")
    frozen = freeze["cases"][name]
    deck = payload["BENCH.cir"]
    checks, binding = inspect(deck.decode(), family)
    expanded = deck
    for inc in (LIB, "ACTUATION.inc"):
        token = f'.include "{inc}"'.encode()
        require(deck.count(token) == 1, "Missing or duplicate include")
        expanded = expanded.replace(token, payload[inc])
    actual = {"bench": digest(deck), "actuation": digest(payload["ACTUATION.inc"]),
              "expanded": digest(expanded)}
    if "WORLD_3D_STATES.npz" in payload:
        actual["world"] = digest(payload["WORLD_3D_STATES.npz"])
    require(actual == frozen, f"{name} frozen identity mismatch: " +
            ", ".join(k for k in actual if actual[k] != frozen.get(k)))
    for fn in (LIB, OSDI):
        require(digest(payload[fn]) == freeze["common_files"][fn], "Model mismatch " + fn)
    return dict(identity=actual, structure=checks), binding


def prepare(name):
    if name.startswith("full-"):
        from .full_integration import prepare_full
        return prepare_full(name)
    spec = read_json("cases.json")[name]
    payload, geometry = assemble(spec)
    result, binding = validate(name, spec["circuit"], payload)
    result.update(name=name, spec=spec, source=read_json("origins.json")[name],
                  projection=geometry, verification="STATIC_MATCH", new_native_runs=0,
                  new_science="UNMEASURED", files={p:digest(b) for p,b in payload.items()})
    return payload, binding, result
