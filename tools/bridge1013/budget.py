"""Measured file sizes and explicit planning scenarios. No remote or native operation."""
import csv, io, math
import zstandard
from production import OLD, TRACE_NAMES, MiB, HERE, CASES, sources, CODE, room, read

def estimate():
    # Scale the actual #312 traces as a sensitivity analysis, not a disk guarantee.
    prior=OLD/'02_r'
    base=read(prior/'native/ARCHIVED.json')['rows']
    trace=compressed=0
    for name in TRACE_NAMES:
        b=((prior if name=='transport.jsonl' else prior/'native')/name).read_bytes()
        trace+=len(b)
        compressed+=len(zstandard.ZstdCompressor().compress(b))
    staged=max(sum(p.stat().st_size for p in [*sources(c),*CODE.glob('*.py')]) for c in CASES)
    total=room()['free']/MiB
    rows=[]
    def add(label,n):
        scale=n/base
        lines=trace*scale/MiB
        # Input stage plus OP, final identity, event summary, two direction previews and metadata.
        fixed=staged/MiB+5
        after=fixed+compressed*scale/MiB
        rows.append(dict(scenario=label,points=n,slots=math.ceil(n/960),order_MiB=(n-1)*17/MiB,
            trace_proxy_MiB=lines,stage_MiB=staged/MiB,permanent_proxy_MiB=after,
            free_sample_MiB=total,after_two_proxy_MiB=total-2*after,
            second_before_publish_one_pending_MiB=total-after-fixed-lines-(n-1)*17/MiB-8,
            two_job_guarantee='UNMEASURED'))
    for tag,n in [('prior_312_density_reference',base),('1714k',1714251),('initial_slots',2048*960),
                  ('dense_sensitivity',4216454)]: add(tag,n)
    f=io.StringIO()
    w=csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n')
    w.writeheader()
    w.writerows(rows)
    return f.getvalue()

if __name__=='__main__': print(estimate(),end='')
