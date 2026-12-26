"""Offline parsing only. No solver or approval file."""
from pathlib import Path
import math,struct,re,csv,json
if not __debug__: raise RuntimeError('assertions required')
def spec(j):
 with (j/'Z_THETA_observations.csv').open(encoding='utf-8-sig') as f:
  rows=list(csv.DictReader(f))
 names={r['candidate_raw_name']:{'V':'voltage','A':'current','s':'time'}[r['unit']] for r in rows}
 assert len(names)==len(rows)==1013 and sum(n.startswith('i(@') for n in names)==130
 return names
def parse(h):
 text=h.decode('latin1')
 assert 'complex' not in text and 'Flags: real' in text
 num=int(re.search(r'No. Variables:\s*(\d+)',text)[1])
 count=int(re.search(r'No. Points:\s*(\d+)',text)[1])
 cols=[l.split() for l in text.split('Variables:\n',1)[1].splitlines() if l.strip() and l.split()[0].isdigit()]
 assert len(cols)==num and all(int(c[0])==k for k,c in enumerate(cols))
 return [(c[1].lower(),c[2].lower()) for c in cols],count
def ready(vals):
 def v(k):return vals['v('+k+')']
 checks={}
 for side in ['xy_xplus','xy_xminus',*[d+'_'+a for d in 'fr' for a in 'ab aonly bonly neither cut restored'.split()]]:
  station=side.startswith('xy_')
  inst=('xg_' if station else 'xbias_')+side+'.reverse_'
  def node(n):return side+'_'+n if station else n+'_'+side
  rail=v(node('rail'))
  checks[side+'.rail']=2.90<=rail<=3.01
  for x,f in [('rest',1/3),('mid',.5),('thr',5/13)]:
   checks[side+'.'+x]=abs(v(node(x))-rail*f)<=.02
  checks[side+'.iref']=0<v(inst+'iref_n' if station else node('iref'))<rail
  checks[side+'.por']=v(node('por'))<.1*rail
  checks[side+'.ok']=v(inst+'por_ok')>.9*rail
  def digital(q,p,b):
   checks[q]=v(q)<.1*rail
   checks[p]=v(p)<.1*rail
   checks[b]=v(b)>.9*rail
  if station:digital(inst+'front_p_col_q',node('p'),node('aqb'))
  else:
   stem='xtheta_'+side+'.reverse_full_pn_op_'
   digital('tq_'+side,stem+'p',stem+'aqb')
   checks['load_'+side]=abs(v('load_'+side)-v(node('mid')))<=.001
 return checks
def check(j):
 h,sep,p=(j/'READY_OP.raw').read_bytes().partition(b'Binary:\n')
 cols,n=parse(h)
 assert sep and n==1 and len(p)==len(cols)*8
 values={};kinds={}
 for (name,k),x in zip(cols,struct.unpack('<%dd'%len(cols),p)):
  assert math.isfinite(x) and (name not in values or (values[name]==x and kinds[name]==k)),name
  values[name]=x;kinds[name]=k
 expected=spec(j)
 missed=[n for n,k in expected.items() if kinds.get(n)!=k and n!='time']
 assert not missed,missed
 common={n:values[n] for n,k in expected.items() if kinds.get(n)==k}
 gates=ready(common)
 return dict(auxiliary=auxiliary(common),width=len(cols),values=common,not_compared=missed,gates=gates)
def compare(j,h,p):
 cols,_=parse(h)
 exp=spec(j)
 assert len(cols)==len(dict(cols))==1013 and dict(cols)==exp and cols[0]==('time','time'),(set(exp.items())-set(cols),set(cols)-set(exp.items()))
 vals={n:x for (n,k),x in zip(cols,struct.unpack('<1013d',p))}
 assert vals['time']==0 and all(map(math.isfinite,vals.values()))
 op=check(j)
 assert op==json.loads((j/'OP_CHECK.json').read_text())
 gates=ready(vals)
 report=dict(auxiliary=auxiliary(vals),time_s=0,gates=gates,not_compared=op['not_compared'],columns=cols)
 for u,k in [('A','current'),('V','voltage')]:
  diff={n:vals[n]-x for n,x in op['values'].items() if exp[n]==k}
  m=max(diff,key=lambda n:abs(diff[n]))
  report[u]=dict(count=len(diff),worst=m,signed=diff[m],rms=math.sqrt(sum(x*x for x in diff.values())/len(diff)))

 assert len(gates)==152 and gates==op['gates'] and all(gates.values())
 return report

def auxiliary(vals):
    names=['v('+s+'_'+k+')' for s in ('xy_xplus','xy_xminus') for k in ('hist','zero')]
    names += ['v(xg_'+s+'.reverse_front_'+k+')' for s in ('xy_xplus','xy_xminus')
              for k in ('n_col_q','n_op_p','n_op_aqb','x_m')]
    names += [f'v({s}_stone_z_{i}_base)' for s in 'rl' for i in range(3)]
    return {n:vals[n] for n in names}
