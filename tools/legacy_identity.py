"""Inspect a fresh historical object graph, without stepping circuit time."""
from collections import Counter
import json
from pathlib import Path
import sys


def main():
    source = Path(__file__).resolve().parents[1] / "legacy"
    sys.path.insert(0, str(source))
    from nexus_v1.circuit.variant_adapter import VariantCircuit
    import governance
    if not Path(governance.__file__).resolve().is_relative_to(source):
        raise ImportError("Unexpected governance source")
    c = VariantCircuit()
    members = c.get_all_neurons()
    shadow = c.shadow_sandbox.neurons
    names = Counter(n.config.neuron_id for n in members)
    exposed = {id(n) for n in members}
    report = c.governance.adjudicator.runtime_check(c, 0)
    registry = c._component_registry
    registry.scan(c, 0)
    summary = registry.summary()
    print(json.dumps(dict(
        initialization_only=True, step_calls=0,
        neurons=len(members), unique_ids=len(names),
        shadow_count=len(shadow), overlapping_ids=len(shadow.keys() & names.keys()),
        identical_objects=sum(id(n) in exposed for n in shadow.values()),
        j2_rejections=sum(r.rule_id == "J2" and r.status == "REJECTED" for r in report),
        registry=summary, write_isolation="UNMEASURED",
    ), ensure_ascii=False, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
