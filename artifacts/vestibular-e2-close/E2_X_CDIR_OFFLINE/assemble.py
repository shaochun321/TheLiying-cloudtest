"""Rebuild only in a new empty directory. Reads the archived inputs, never runs a simulator."""
from pathlib import Path as P
import re,csv,json,hashlib,collections,sys,math,shutil,io,zipfile
if not __debug__: raise RuntimeError('checks required')
W=P('/workspace');O=W/'output';R=W/'TheLiying-cloudtest';U=R/'THERMAL-G3_actual_host/native'
D=O/'VESTIBULAR_D_X';H=O/'thermal-g3-planar-run185-20261202'
A=O/'D3_X_THETA_A200_R2'; T=O/'VESTIBULAR_D_X_THETA'
root=P(sys.argv[1]);root.mkdir(exist_ok=False)
refs={}
def src(f,expect=None):
 b=f.read_bytes();s=hashlib.sha256(b).hexdigest();refs[str(f)]=s
 if expect:assert s==expect,(f,s)
 return b
def table(file,fields,rows):
 with (root/file).open('x',encoding='utf-8-sig',newline='') as fp:
  w=csv.writer(fp);w.writerow(fields.split());w.writerows(rows)
def readcsv(b):return list(csv.reader(io.StringIO(b.decode('utf-8-sig'))))[1:]
def put(name,b):(root/name).write_bytes(b)
prev=zipfile.ZipFile(io.BytesIO(src(W/'shared/downloads/E0_E1_316.zip','77b3ae462ea11b91979431febbbe4718cfb836ee3b83f7193bb435182c453c76')))
evidence=readcsv(prev.read('E1/EVIDENCE.csv'))
parents={int(x[1]):x for x in evidence}
model=json.loads(src(A/'01_f/native/MODEL.json'))
src(U/'b1_klu/ngspice',model['backend']['sha256'])
modelhash={'c05_ekv26_typ.lib':model['library'],'ekv26_linux.osdi':model['OSDI']}
for n in (301,302,303,304,305,306,311,312):
 row=parents[n];d=P(row[-1]);lock=json.loads(src(d/'FREEZE.json',row[2]));idx=lock.get('identity',lock)
 for fn,h in modelhash.items():
  b=src(d/fn,h);assert h in idx.values()
  if n==311:put(fn,b)
 name='X_SIGMA' if n<304 else 'X_THETA'
 inc=src(d/(name+'.inc'));assert hashlib.sha256(inc).hexdigest() in idx.values()
 assert inc==src(O/'VESTIBULAR_C'/(name+'.inc'))
 f=next(d.glob('*.pwl.inc')); b=src(f,row[4]);assert row[4] in idx.values()
 assert src(d/(name+'_observations.csv'))==src(O/'VESTIBULAR_C'/(name+'_observations.csv'))
 assert set(json.loads(src(d/'archive/FORMAT.json'))['names'])=={t[0] for t in readcsv(src(d/(name+'_observations.csv')))}
inputs=[]
for case,n in [('S',306),('f',311),('r',312)]:
 row=parents[n];b=src(P(row[-1])/(case+'.pwl.inc'),row[4]);put(case+'.pwl.inc',b)
 groups=re.findall(r'(?ms)^V_(\w+) (\w+) 0 PWL\(\n(.*?)^\+ \)',b.decode())
 assert len(groups)==6 and {x[1] for x in groups}=={f'{k}_fork_x_{j}_gyro_demod' for k in 'rl' for j in range(3)}
 for name,node,text in groups:
  a=[tuple(map(float,l.split()[1:])) for l in text.splitlines()]
  assert a[0]==(0,0) and a[-1][0]==2.4 and all(x[0]<y[0] for x,y in zip(a,a[1:]))
  assert all(len(q)==2 and all(map(math.isfinite,q)) for q in a)
  vals=[v for t,v in a];assert (max(map(abs,vals))==0)==(case=='S')
  inputs.append([case,n,row[2],row[4],node,len(a),min(vals),max(vals)])
table('inputs.csv','case prior_ordinal freeze_sha256 PWL_sha256 channel points min max',inputs)
s,t=[src(O/f'VESTIBULAR_C/X_{x}.inc').decode() for x in ['SIGMA','THETA']]
common=s[:s.index('.subckt isolated_bias')]
assert t[:t.index('.subckt isolated_bias')]==common
def body(name,text):
 return re.search(r'(?ms)^\.subckt '+name+r' .*?^\.ends '+name+r'\n',text)[0]
# Preserve native mother definitions for all other replicas.
def expose(name,text,ext):
 core=body(name,text);a=core.splitlines()
 a[0]=a[0].replace(name,name+'_e')+' '+' '.join(ext)
 a[-1]+='_e'
 assert all(v in core for v in ext)
 return text.replace(core,core+'\n'.join(a)+'\n')
s=expose('sigma_dual',s,['reverse_full_sgw12'+k+'_op_aqb' for k in 'fr'])
t=expose('theta_core',t,['reverse_full_pn_op_aq'])
s=s.replace('isolated_bias','sigma_bias')
t=t[len(common):].replace('isolated_bias','theta_bias')
def rename(x):
 return re.sub(r'\bload_([fr])_restored\b',r'theta_load_\1_restored',x)
t=rename(t)
s,c=re.subn(r'(?m)^(Xs_full .*?) sigma_dual$',r'\1 sf_aqb sr_aqb sigma_dual_e',s);assert c==1
for k in 'fr':
 t,c=re.subn(r'(?m)^(Xtheta_'+k+r'_ab .*?) theta_core$',r'\1 t'+k+'_aq theta_core_e',t);assert c==1
deb=src(H/'CANDIDATE.cir','1bec3d765db28ef6025207bfe3eceae35b1784c9be3ffa061263a1d7fe27898f').decode().splitlines()
cards=[l for l in deb if re.match(r'^[nrc]fr_full_(cdw|agw|ld|load)',l)]
assert cards==[x[2] for x in readcsv(prev.read('E1/RUN185_cards.csv'))] and len(cards)==154
pins='fr_vsrc fr_vdd fr_vrest fr_vthr fr_vmid fr_por_hold fr_iref_n fr_full_sgw12f_op_aqb fr_full_sgw12r_op_aqb fr_full_pn_op_aq fr_full_np_op_aq'
deck=s+t+'.subckt cdir185 '+pins+'\n'+'\n'.join(cards)+'\n.ends cdir185\nXbias_cd src_cd rail_cd rest_cd thr_cd mid_cd por_cd iref_cd irefp_cd theta_bias\nXcd src_cd rail_cd rest_cd thr_cd mid_cd por_cd iref_cd sf_aqb sr_aqb tf_aq tr_aq cdir185\n'
put('E2.inc',deck.encode())
aliases={'xs_full.reverse_full_sgw12'+k+'_op_aqb':'s'+k+'_aqb' for k in 'fr'}
aliases.update({'xtheta_'+k+'_ab.reverse_full_pn_op_aq':'t'+k+'_aq' for k in 'fr'})
def remap(x):
 for k,v in aliases.items():x=re.sub(r'(?<![a-z0-9_.])'+re.escape(k)+r'(?![a-z0-9_.])',v,x)
 return x
# Flat incidence verification for this specific one-level hierarchy.
def flat(text):
 insert={};top=[];state=None
 for l in text.lower().splitlines():
  a=l.split()
  if not a or a[0].startswith('*'):continue
  if a[0]=='.subckt':
   assert state is None and a[1] not in insert and len(set(a[2:]))==len(a[2:])
   state=a[1];insert[state]=(a[2:],[])
  elif a[0]=='.ends':assert a[1]==state;state=None
  else:(top if state is None else insert[state][1]).append(a)
 assert state is None
 devices={}
 def add(a,x='',link=None):
  ty=a[0][0];key=ty+'.'+x+'.'+a[0] if x else a[0]
  assert key not in devices,key
  length={'n':4,'v':2,'b':2,'r':2,'c':2}[ty]
  def node(v):return v if not x or v=='0' else link.get(v,x+'.'+v)
  devices[key]=([node(y) for y in a[1:length+1]],a[length+1:])
 seen=set()
 for a in top:
  if a[0][0]!='x':add(a);continue
  assert a[0] not in seen;seen.add(a[0])
  ports,lines=insert[a[-1]];assert len(ports)==len(a)-2
  for l in lines:add(l,a[0],dict(zip(ports,a[1:-1])))
 return devices
dev=flat(deck)
old={}
for name in ['SIGMA','THETA']:
 for k,(ends,tail) in flat(src(O/f'VESTIBULAR_C/X_{name}.inc').decode()).items():
  val=([remap(rename(n) if name=='THETA' else n) for n in ends],tail)
  if k in old:assert val==old[k] and 'fork_x' in k
  old[k]=val
assert all(dev[k]==v for k,v in old.items()),[(k,v,dev[k]) for k,v in old.items() if dev[k]!=v][:2]
assert all('.xcd.' in k or '.xbias_cd.' in k for k in dev.keys()-old.keys())
assert collections.Counter(x[0] for x in dev)==dict(n=1890,r=859,c=1640,b=8,v=36)
table('incidence.csv','device terminals parameters origin',([k,' '.join(u),' '.join(v),'D' if k in old else 'RUN185' if '.xcd.' in k else 'CD_bias'] for k,(u,v) in dev.items()))
nodes={n for u,v in dev.values() for n in u}
bind=[]
for k in 'fr':
 other='r' if k=='f' else 'f'
 for port,expected in [('s'+k+'_aqb',[(k,'hsf_sw'),(other,'hcf_sw')]),('t'+k+'_aq',[(k,'st_mp'),(k,'kp')])]:
  exp={'n.xcd.nfr_full_cdw12'+d+'_'+j for d,j in expected}
  loads={d for d,(u,v) in dev.items() if d.startswith('n.xcd.') and port in u}
  assert loads==exp
  for d in sorted(loads):
   u,v=dev[d];assert u[1]==port
   bind.append([port,d,*u,*v])
table('bindings.csv','net device D G S B model W L',bind)
cols={};mapping=[]
for name in ['SIGMA','THETA']:
 for raw,unit,meta in readcsv(src(O/f'VESTIBULAR_C/X_{name}_observations.csv')):
  adjust=lambda z:remap(rename(z) if name=='THETA' else z)
  key=adjust(raw);value=unit,adjust(meta)
  if key in cols:assert cols[key]==value and ('fork_x' in key or key=='time')
  cols[key]=value;mapping.append([name,raw,key,unit])
assert len(cols)==1174
table('mapping.csv','origin old_name new_name unit',mapping)
def volt(n):
 assert n in nodes and 'v('+n+')' not in cols,n
 cols['v('+n+')']=('V','node')
def current(d):
 assert 'i(@'+d+'[id])' not in cols,d
 cols['i(@'+d+'[id])']=('A',' '.join(dev[d][0]))
for n in sorted(nodes):
 if n.startswith('xcd.'):volt(n)
for n in 'src_cd rail_cd rest_cd thr_cd mid_cd por_cd iref_cd irefp_cd xbias_cd.reverse_porc xbias_cd.reverse_porx xbias_cd.reverse_por_ok'.split():volt(n)
cols['i(v.xbias_cd.vreverse_src)']=('A','source + to 0')
for k in 'fr':
 for end in 'hsf_sw hcf_sw st_mh st_mp rm_md rm_mo kh kp km1 km2 km3 km4 kporclamp dis porm sh1 sh2 cbuf1_p cbuf1_n'.split():current('n.xcd.nfr_full_cdw12'+k+'_'+end)
 for end in 'cp bias refn refp'.split():current('n.xcd.nfr_full_agw12'+k+'_'+end)
 for pn in 'pn':
  current('n.xs_full.nreverse_full_sgw12'+k+'_op_ab'+pn)
  current('n.xtheta_'+k+'_ab.nreverse_full_pn_op_sh2'+pn)
print('columns',len(cols),collections.Counter(x[0] for x in cols.values()))
assert len(cols)==1312
for key,(unit,meta) in cols.items():
 if unit=='V':assert key[2:-1] in nodes or key[2:-1].endswith('_demod'),key
 elif key.startswith('i(@'):
  d=key[3:-5];assert dev[d][0]==meta.split(),(key,dev[d][0],meta)
  for n in dev[d][0]:assert n=='0' or 'v('+n+')' in cols,(key,n)
 elif unit=='A':assert key[2:-1] in dev,key
order=sorted(cols,key=lambda k:('sVA'.index(cols[k][0]),k))
table('observations.csv','candidate_raw_name unit node_or_DGSB',([k,*cols[k]] for k in order))
def commands(names):return ''.join('save '+(n[2:-1] if n.startswith('i(@') else n)+'\n' for n in names)
for case in 'Sfr':
 text=f"""* E2_X_CDIR_{case} offline candidate, isolated staging only
.include "c05_ekv26_typ.lib"
.include "E2.inc"
.include "{case}.pwl.inc"
.temp 20
.options klu method=gear reltol=1e-5 abstol=1e-16 trtol=1
.tran 5e-06 2.4 0 0.000125
.control
pre_osdi ./ekv26_linux.osdi
set num_threads=1
set filetype=binary
echo TG3_READY_OP_ATTEMPTED
save all
{commands(n for n in order if n.startswith('i(@'))}op
write READY_OP.raw all
let op_verified = 0
shell python3 -B op_check.py
source approved.cmd
delete all
{commands(order[1:])}if op_verified
echo TG3_OP_VERIFIED
echo TG3_READY_TRANSIENT_STARTED
run accepted.raw
rusage all
end
quit
.endc
.end
"""
 put('E2_X_CDIR_'+case+'.cir',text.encode())
# Recheck interface ownership without using the observer projection as the circuit.
def topnodes(which):
 vals=flat(src(O/f'VESTIBULAR_C/X_{which}.inc').decode())
 return {rename(z) if which=='THETA' else z for u,v in vals.values() for z in u if '.' not in z}
shared=topnodes('SIGMA')&topnodes('THETA')
assert all(z=='0' or '_fork_x' in z for z in shared),shared
assert sum(d.startswith('v.') and d.endswith('.vreverse_src') for d in dev)==18
for k in 'lr':
 for kind,size in [('aqb',15),('p',6)]:
  target=k+'_fork_x_gyro_'+kind
  assert sum(u[1]==target for d,(u,v) in dev.items() if d.startswith('n'))==size
# Every body must return to the source of the owning instance or ground.
def domain(x):
 if x=='xcd':return 'cd'
 return re.sub(r'^(xg_|xbias_|xs_|x(inv|load)_[fr]_|xtheta_)','',x)
domains={}
for d,(u,v) in dev.items():
 if d.startswith('v.') and d.endswith('.vreverse_src'):
  x=d.split('.')[1];dom=domain(x)
  assert u[1]=='0' and v==['dc','3.0'] and dom not in domains
  assert 'i('+d+')' in cols
  domains[dom]=[d,u[0],0,0]
for d,(u,v) in dev.items():
 if d.startswith('n'):
  dom=d.split('_',2)[2] if d.startswith('ndummy_') else domain(d.split('.')[1]); a=domains[dom]
  assert (v[0]=='nch' and u[3]=='0') or (v[0]=='pch' and u[3]==a[1]),(d,u,v)
  a[2 if v[0]=='pch' else 3]+=1
assert len({r[1] for r in domains.values()})==18
def supply_rows():
 for dom,(d,srcname,pc,nc) in sorted(domains.items()):
  refs=[dom+'_'+w if dom.endswith('gyro') else w+'_'+dom for w in ['rail','rest','mid','thr','por']]
  assert all('v('+n+')' in cols for n in refs+[srcname])
  yield [dom,d,srcname,*refs,pc,nc,'0']
table('supply.csv','domain source P_body rail rest mid thr por P_count N_count N_body',supply_rows())
# Static gates and replay only old saved operating points. Never mix independent values.
from op_check import spec,opdata,gates
import op_check,ctypes
for fn in ['op_check.py','assemble.py']:put(fn,P(__file__).with_name(fn).read_bytes())
expected=spec(root)
rules=gates();assert len({u for _,u,_,_ in rules})==len(rules)==222
for _,n,_,ref in rules:assert 'v('+n+')' in expected and 'v('+ref+')' in expected
table('OP_GATES.csv','domain node condition reference',rules)
history=[]
for n in [301,302,303,304,305,306,311,312]:
 row=parents[n];d=P(row[-1]);src(d/'READY_OP.raw')
 vv,types=opdata(d/'READY_OP.raw')
 gate=json.loads(src(d/'OP_CHECK.json'))
 assert all(gate['gates'].values())
 assert all(vv[k]==x for k,x in gate['values'].items())
 is_sig=n<304
 adapted={remap(k if is_sig else rename(k)):v for k,v in vv.items()}
 sel=[z for z in rules if z[0]!='cd' and (z[0].endswith('gyro') or ((z[0] in ('full','open','restored'))==is_sig))]
 # Same declarative predicate implementation, filtered to actual source domains.
 res=op_check.evaluate(adapted,sel)
 assert len(res)==(65 if is_sig else 154) and all(res.values())
 order=json.loads(src(d/'archive/FORMAT.json'))['names']
 assert all(remap(k if is_sig else rename(k)) in expected for k in order)
 assert all(types[k]==expected[remap(k if is_sig else rename(k))] for k in order if k!='time')
 history.append([row[0],n,row[2],len(order),len(gate['gates']),len(res),'PASS'])
table('PARENT_OP.csv','identity ordinal FREEZE_SHA256 raw_names original_checks mapped_checks offline_replay',history)
for case in 'Sfr':
 script=(root/f'E2_X_CDIR_{case}.cir').read_text()
 assert script.count('\nrun accepted.raw\n')==1 and script.count('\nop\n')==1
 a,b=script.split('delete all\n')
 assert len(re.findall(r'(?m)^save @',a))==250
 saves=[k.split()[1] for k in b.splitlines() if k.startswith('save ')]
 assert len(saves)==1311 and {'i('+k+')' if k.startswith('@') else k for k in saves}==set(expected)-{'time'}
 assert not re.search(r'(?im)^\.(ic|nodeset)\b|\buic\b',script+deck)
for f in [R/'tools/bridge1013_r'/n for n in ('channel.py','bridge.py','production.py','inherited.py')]+[R/'tools/archive193.py',U/'b1_klu/OBSERVATION_ONLY_209.diff']:src(f)
bound=ctypes.CDLL('libzstd.so.1').ZSTD_compressBound
bound.argtypes=[ctypes.c_size_t];bound.restype=ctypes.c_size_t
cap=lambda rows:4+32768+1312*bound(rows*8)
assert cap(748)<=8000000<cap(749)
index=dict(first_row=10**15-1,rows=736,raw_payload_sha256='0'*64,columns=[[10**15-1,bound(736*8)]]*1312,roundtrip_sha256='0'*64)
ix=len(json.dumps(index,separators=(',',':')).encode());assert ix<=32768
prefix='gpt/thermal-g3/v6/2026-12-14/vestibular-e/e2-x-cdir-v1/'
names=[f'block-{i:06}.bin' for i in range(2048)]+['transport.bin','admission.json']+[f'meta-{i:06}.bin' for i in range(48)]+['INDEX.json']
keys=[prefix+'00_storage_probe/'+v for v in ['block-000000.bin','meta-000000.bin','INDEX.json']]
keys.extend(prefix+d+'/'+k for d in ('01_S','02_f','03_r') for k in names)
assert len(keys)==len(set(keys))==6300
put('E2_ALL_KEYS.txt',('\n'.join(keys)+'\n').encode())
budget=dict(stage='offline candidate only',starts_added=0,base_ordinal=316,OP_gates=len(rules),domains=18,
   per_case_cards=dict(collections.Counter(d[0] for d in dev),PWL=6),columns=len(cols),Id=250,volts=1043,source_I=18,time=1,
   stride=1312*8,rows=736,block_bound=cap(736),max_guaranteed_rows=748,bound_at_max=cap(748),bound_at_749=cap(749),
   index_budget=32768,index_estimate=ix,keys=len(keys),data_slots_per_case=2048,meta_slots_per_case=48,
   signed=False,prior_OP_sources=len(history),native_E2='UNMEASURED')
put('BUDGET.json',(json.dumps(budget,indent=2)+'\n').encode())
table('provenance.csv','file sha256',sorted(refs.items()))
