"""Invoked synchronously after ngspice closes the OP write."""
import json
import math
import re
import struct
from pathlib import Path


def check_op(job):
    raw = (job / 'READY_OP.raw').read_bytes()
    head, sep, payload = raw.partition(b'Binary:\n')
    text = head.decode('latin1')
    width = int(re.search(r'No. Variables:\s*(\d+)', text)[1])
    points = int(re.search(r'No. Points:\s*(\d+)', text)[1])
    if not sep or points != 1 or len(payload) != 8 * width or 'complex' in text:
        raise ValueError('incomplete OP')
    fields = [line.split() for line in text.split('Variables:\n', 1)[1].splitlines()
              if line.strip() and line.split()[0].isdigit()]
    values = {}
    kinds = {}
    for i, (parts, value) in enumerate(zip(fields, struct.unpack(f'<{width}d', payload), strict=True)):
        name = parts[1].lower()
        if int(parts[0]) != i or not math.isfinite(value):
            raise ValueError(name)
        if name in values and (value != values[name] or kinds[name] != parts[2]):
            raise ValueError('conflicting duplicate ' + name)
        values[name] = value
        kinds[name] = parts[2]
    specs = json.loads((job / 'CURRENTS.json').read_text())
    if len(specs) != 32 or any(kinds.get(n) != 'current' for n in specs):
        raise ValueError('OSDI current columns')
    gates = {}
    for name in ['warm_ready'] + [f'ready_{i}' for i in range(117)]:
        matches = [values[k] for k in (name, f'v({name})') if k in values]
        if matches != [1.0]:
            raise ValueError(f'{name} {matches}')
        gates[name] = matches[0]
    return dict(gates=gates, Id_A={n: values[n] for n in specs}, width=width)


def release(job):
    result = check_op(job)
    (job / 'OP_CHECK.json').write_text(json.dumps(result, indent=2))
    temp = job / 'approved.tmp'
    temp.write_text('*ng_script\nlet op_verified = 1\n')
    temp.replace(job / 'approved.cmd')


if __name__ == '__main__':
    release(Path.cwd())
