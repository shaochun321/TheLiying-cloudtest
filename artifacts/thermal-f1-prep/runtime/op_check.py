"""One internal cold OP. Powered readiness is checked in the actual transient."""
from pathlib import Path
import math, struct, re, csv, json, os

if not __debug__:
    raise RuntimeError('checks required')

def ready(values):
    gates={}
    for n in ('vsrc','vdd','vmid','vthr','vrest','vthe'):
        gates[n+'_off']=abs(values['v('+n+')'])<=1e-3
    for site in '123':
        for node in ('te','tp','tn'):
            key='s'+site+'_'+node
            gates[key+'_ambient']=abs(values['v('+key+')']-18.5)<=1e-3
    return gates

def parse(h):
    text=h.decode('latin1')
    assert re.search(r'(?m)^Flags:\s*real\s*$',text)
    num=int(re.search(r'No. Variables:\s*(\d+)',text)[1])
    points=int(re.search(r'No. Points:\s*(\d+)',text)[1])
    cols=[l.split() for l in text.split('Variables:\n',1)[1].splitlines() if l.strip()]
    assert len(cols)==num and all(int(c[0])==k and len(c)>=3 for k,c in enumerate(cols))
    return [(c[1].lower(),c[2].lower()) for c in cols],points
def spec(j):
    with (j/'observations.csv').open(encoding='utf-8-sig') as f: rows=list(csv.reader(f))[1:]
    names={n:{'V':'voltage','A':'current','s':'time'}[u] for n,u,_ in rows}
    assert len(names)==len(rows)==1271 and sum(n.startswith('i(@') for n in names)==238
    return names
def opdata(path):
    h,sep,p=path.read_bytes().partition(b'Binary:\n')
    assert sep and b'Plotname: Operating Point' in h
    cols,n=parse(h)
    assert n==1 and len(p)==len(cols)*8
    values={};kinds={}
    for (name,k),x in zip(cols,struct.unpack('<%dd'%len(cols),p)):
        assert math.isfinite(x) and (name not in values or (values[name]==x and kinds[name]==k)),name
        values[name]=x;kinds[name]=k
    return values,kinds
def check(j):
    v,kinds=opdata(j/'READY_OP.raw')
    expected=spec(j)
    missed=[n for n,k in expected.items() if kinds.get(n)!=k and n!='time']
    assert not missed,missed
    common={n:v[n] for n,k in expected.items() if n!='time'}
    return dict(values=common,gates=ready(common),OP_unique=len(v))
def first(j,h,row):
    """Call only after Binary newline and one complete row are available. h excludes Binary."""
    assert b'Plotname: Transient Analysis' in h
    cols,_=parse(h);exp=spec(j)
    assert len(cols)==len(dict(cols))==1271 and dict(cols)==exp and cols[0]==('time','time')
    vals={n:x for (n,k),x in zip(cols,struct.unpack('<1271d',row))}
    assert vals['time']==0 and all(map(math.isfinite,vals.values()))
    op=check(j)
    assert op==json.loads((j/'OP_CHECK.json').read_text())
    assert all(op['gates'].values()) and ready(vals)==op['gates']
    report=dict(time_s=0,columns=cols,gates=op['gates'])
    for u,k in [('A','current'),('V','voltage')]:
        diff={n:vals[n]-x for n,x in op['values'].items() if exp[n]==k}
        m=max(diff,key=lambda n:abs(diff[n]))
        report[u]=dict(count=len(diff),worst=m,signed=diff[m],rms=math.sqrt(sum(x*x for x in diff.values())/len(diff)))
    return report
if __name__=='__main__':
    j=Path.cwd()
    # Future staging must independently ensure no stale gate file exists before process creation.
    assert not (j/'approved.cmd').exists()
    op=check(j)
    with (j/'OP_CHECK.json').open('x') as out:
        json.dump(op,out,allow_nan=False);out.flush();os.fsync(out.fileno())
    assert all(op['gates'].values())
    with (j/'approved.tmp').open('x') as out:
        out.write('*ng_script\nlet op_verified = 1\n');out.flush();os.fsync(out.fileno())
    (j/'approved.tmp').replace(j/'approved.cmd')

def powered(data):
    """F1 only. Apply on every original sample in the powered [9,10) s interval."""
    import numpy as np
    t=data['time']
    mask=(t>=9)&(t<10)
    if not mask.any():
        return 0,[]
    v=lambda n: data['v('+n+')'][mask]
    rail=v('vdd')
    rules={'supply':(rail>=2.9)&(rail<=3.01),'released':(v('por_ok')>.9*rail)&(v('por_hold')<.1*rail)}
    for n,f in [('vmid',.5),('vrest',1/3),('vthr',5/13),('vthe',18/38)]:
        rules[n]=abs(v(n)-rail*f)<=.02
    for n in ('iref_n','ilim_n','istep_n'):
        rules[n]=(v(n)>0)&(v(n)<rail)
    for n in ('load_pos','load_neg'):
        rules[n]=abs(v(n)-v('vmid'))<=.0091490314693045
    for k in '123':
        rules['s'+k+'_te']=abs(v('s'+k+'_te')-18.5)<.001
        rules['gw'+k+'_col_q']=v('gw'+k+'_col_q')<rail*.1
    for stem in ['gw'+k for k in '123']+[b+d for b in ('sgw','thw','cdw') for d in ('12f','12r','23f','23r')]:
        rules[stem]=(v(stem+'_op_p')<rail*.1)&(v(stem+'_op_aq')<rail*.1)&(v(stem+'_op_aqb')>.9*rail)
        if not stem.startswith('gw'):
            rules[stem+'_q']=v(stem+'_q')<rail*.1
    return int(mask.sum()),sorted(k for k,y in rules.items() if not np.all(y))
