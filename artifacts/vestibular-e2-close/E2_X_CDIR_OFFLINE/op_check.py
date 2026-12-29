"""E2 native OP and first-frame gates. This module does not start a solver."""
from pathlib import Path
import math,struct,re,csv,json,os
if not __debug__:raise RuntimeError('checks required')
def gates():
    rules=[]
    for name in ['l_fork_x_gyro','r_fork_x_gyro','full','open','restored',*[d+'_'+a for d in 'fr' for a in 'ab aonly bonly neither cut restored'.split()],'cd']:
        station=name.endswith('_gyro')
        inst=('xg_' if station else 'xbias_')+name+'.reverse_'
        def net(kind):return name+'_'+kind if station else kind+'_'+name
        rail=net('rail')
        def check(n,test,ref=None):rules.append((name,n,test,ref or rail))
        check(rail,'2.90..3.01')
        for n in ('rest','mid','thr'):check(net(n),n)
        check(inst+'iref_n' if station else net('iref'),'bias')
        check(net('por'),'low');check(inst+'por_ok','high')
        def digital(q,p,b):
            check(q,'low');check(p,'low');check(b,'high')
        if station:
            digital(inst+'front_p_col_q',net('p'),net('aqb'))
        elif name in ['full','open','restored']:
            for d in 'fr':
                b='s'+d+'_aqb' if name=='full' else 'xs_'+name+'.reverse_full_sgw12'+d+'_op_aqb'
                digital('q_'+d+'_'+name,'p_'+d+'_'+name,b)
                check('load_'+d+'_'+name,'load',net('mid'))
        elif name=='cd':
            for d in 'fr':
                stem='xcd.fr_full_cdw12'+d+'_'
                digital(stem+'q',stem+'op_p',stem+'op_aqb')
                check('xcd.fr_full_load_'+('pos' if d=='f' else 'neg'),'load',net('mid'))
        else:
            stem='xtheta_'+name+'.reverse_full_pn_op_'
            digital(net('tq'),stem+'p',stem+'aqb')
            check(('theta_' if name.endswith('_restored') else '')+net('load'),'load',net('mid'))
    assert len(rules)==212
    for d in 'fr':
        rules.append((d+'_ab','t'+d+'_aq','low','rail_'+d+'_ab'))
        for sub in ('hs','hc','hcg','op_aq'):
            rules.append(('cd','xcd.fr_full_cdw12'+d+'_'+sub,'low','rail_cd'))
    return rules
def evaluate(values,rules):
    result={}
    for domain,n,test,ref in rules:
        x=values['v('+n+')'];y=values['v('+ref+')']
        result[n]={'2.90..3.01':2.90<=x<=3.01,'rest':abs(x-y/3)<=.02,'mid':abs(x-y/2)<=.02,
          'thr':abs(x-y*5/13)<=.02,'bias':0<x<y,'low':x<.1*y,'high':x>.9*y,'load':abs(x-y)<=.001}[test]
    assert len(result)==len(rules)
    return result
def ready(values):return evaluate(values,gates())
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
    assert len(names)==len(rows)==1312 and sum(n.startswith('i(@') for n in names)==250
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
    assert len(cols)==len(dict(cols))==1312 and dict(cols)==exp and cols[0]==('time','time')
    vals={n:x for (n,k),x in zip(cols,struct.unpack('<1312d',row))}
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
