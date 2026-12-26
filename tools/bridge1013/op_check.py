"""In-process OP interlock invoked from the existing batch control."""
import gate,json,os
from pathlib import Path
if not __debug__:raise RuntimeError('assertions required')
j=Path.cwd()
op=gate.check(j)
with (j/'OP_CHECK.json').open('x') as out:
    json.dump(op,out,indent=2,allow_nan=False)
    out.flush();os.fsync(out.fileno())
assert len(op['gates'])==152 and all(op['gates'].values()),[k for k,x in op['gates'].items() if not x]
tmp=j/'approved.tmp'
tmp.write_text('*ng_script\nlet op_verified = 1\n')
tmp.replace(j/'approved.cmd')
