"""Use the two published 1013-column jobs as storage references. No new solve."""
import csv, io, math, hashlib
import zstandard
from production import FORWARD, PRIOR, MiB, CASES, sources, CODE, room, read, lines, sha, require, SLOTS
from bridge import ROWS

def reference(folder):
    parent=FORWARD/folder
    n=read(parent/'VERIFIED.json')['raw']['rows']
    require((n-1)*17==read(parent/'ORDER_RECEIPT.json')['bytes'],'order size')
    total=compressed=0
    for row in lines(parent/'COMPACT.jsonl'):
        name=row['member']
        p=(parent if name=='transport.jsonl' else parent/'native')/(name+'.zst')
        require(sha(p)==row['zst'],'trace fingerprint')
        compressed+=p.stat().st_size
        h=hashlib.sha256()
        with p.open('rb') as f,zstandard.ZstdDecompressor().stream_reader(f) as stream:
            while chunk:=stream.read(MiB):
                total+=len(chunk)
                h.update(chunk)
        require(h.hexdigest()==row['original'],'trace round trip')
    kept=read(parent/'STORAGE.json')['local_bytes']
    return n,total,compressed,kept

def estimate():
    refs=[reference(d) for d in PRIOR]
    stage=[sum(p.stat().st_size for p in [*sources(c),*CODE.glob('*.py')]) for c in CASES]
    free=room()['free']
    rows=[]
    for label,counts in [('prior_pair',tuple(r[0] for r in refs)),
                         ('initial_slots',(SLOTS*ROWS,)*2),('dense_sensitivity',(4216454,)*2)]:
        available=free
        for c,n,(base,trace,comp,kept),src in zip(CASES,counts,refs,stage,strict=True):
            # Approximate retained files by measured non-traces plus scaled compressed traces.
            # Allow for additional protocol/metadata and allocation rounding.
            fixed=max(kept-comp,src)+256*1024
            retained=fixed+math.ceil(comp*n/base)
            expanded=math.ceil(trace*n/base)
            pending=8*MiB
            order=(n-1)*17
            rows.append(dict(scenario=label,case=c,prior_rows=base,prior_kept_MiB=kept/MiB,
                points=n,slots=math.ceil(n/ROWS),stage_sources_MiB=src/MiB,
                before_proxy_MiB=available/MiB,after_stage_proxy_MiB=(available-src-256*1024)/MiB,
                order_MiB=order/MiB,trace_proxy_MiB=expanded/MiB,
                before_publish_one_pending_proxy_MiB=(available-fixed-expanded-order-pending)/MiB,
                kept_proxy_MiB=retained/MiB,after_proxy_MiB=(available-retained)/MiB,
                two_job_guarantee='UNMEASURED'))
            available-=retained
    f=io.StringIO()
    w=csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n');w.writeheader();w.writerows(rows)
    return f.getvalue()

if __name__=='__main__': print(estimate(),end='')
