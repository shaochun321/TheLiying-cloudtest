"""Rebuild only in a new empty directory. Reads the archived inputs, never runs a simulator."""
from pathlib import Path as P
import re,csv,json,hashlib,collections,sys,math,shutil,io,zipfile
if not __debug__: raise RuntimeError('checks required')
W=P('/workspace');O=W/'output';R=W/'TheLiying-cloudtest';U=R/'THERMAL-G3_actual_host/native'
X=O/'E2_X_CDIR_OFFLINE'
T=O/'Z_THETA_BATCH1/inputs'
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
parents={}
parents[297]=('xy','VESTIBULAR_D/01_xy','a2a69eac2f960815c4cc6197dc7a462d660f95e2f6520606f0bf326a9abecfc6','997ae43988cdef90ca26fb36be4e0c16165a7820aebcd167b64036ae2c2e0f62','9c35037211da6c429b0cb5d9bc6a8685a86a8d637d8ed4b74c70924666fd1b3b')
parents[299]=('minus_xy','VESTIBULAR_D/02_minus_xy_R1','aa80c1de31df3130b2f7f99284fae2095ced99f1ba5bb9da94031e886e0686ac','997ae43988cdef90ca26fb36be4e0c16165a7820aebcd167b64036ae2c2e0f62','a41ef23582e173a69e111bfd12746fedde93074f7da52e4e8902368b062b7c40')
parents[300]=('TplusZ','VESTIBULAR_D/03_TplusZ_R1','aa80c1de31df3130b2f7f99284fae2095ced99f1ba5bb9da94031e886e0686ac','997ae43988cdef90ca26fb36be4e0c16165a7820aebcd167b64036ae2c2e0f62','c2c834b1bfa6a4daabdc10c7b8c07dd89defcbc5740533b4dc907cd486af2d86')
parents[313]=('f','Z_THETA_BATCH1/01_f','4daa9fbf0ca4056960b1ebde86c4a0a9ee8ebe24627f4d482cc156c0bee47bb7','4dd6348e220ba44640f806d191f468622c9c7c1e6fdd8f682a2eff4c5b79a017','89fad851af7e0ac4e255094ff55ee8f0173b512f2ba5f89f12121b477cdd3c53')
parents[314]=('f_ctrl','Z_THETA_BATCH1/02_f_ctrl','4daa9fbf0ca4056960b1ebde86c4a0a9ee8ebe24627f4d482cc156c0bee47bb7','4dd6348e220ba44640f806d191f468622c9c7c1e6fdd8f682a2eff4c5b79a017','7ed79bda7f8b3086317d67f5a477cfb6e8f7a1f368f494fc521c64ef27f28483')
parents[315]=('r','Z_THETA_BATCH2/01_r','556f99d697e81866d799c5094c1b0ae26e14558e81ea05d22676e6af5fa75559','4dd6348e220ba44640f806d191f468622c9c7c1e6fdd8f682a2eff4c5b79a017','7fbe270db03eabd6bfd18a6e9e8f0d987f9321c0dc7457f3d2dd736acb2c7074')
parents[316]=('r_ctrl','Z_THETA_BATCH2/02_r_ctrl','556f99d697e81866d799c5094c1b0ae26e14558e81ea05d22676e6af5fa75559','4dd6348e220ba44640f806d191f468622c9c7c1e6fdd8f682a2eff4c5b79a017','fde35dac3dd05c3f54d240f564c86442a5dbd3609f57aca3f5f38759f182e91d')

model=json.loads(src(O/'joint_preflight/MODEL.json'))
src(U/'b1_klu/ngspice',model['backend']['sha256'])
modelhash={'c05_ekv26_typ.lib':model['library'],'ekv26_linux.osdi':model['OSDI']}
for n,(case,folder,fr,inc,pwl) in parents.items():
 j=O/folder/'native';sig=n<310;name='Z_SIGMA' if sig else 'Z_THETA'
 src(j/('FREEZE.json' if n==297 else 'FREEZE_R1.json') if sig else j.parent.parent/'FREEZE.json',fr)
 assert src(j/(name+'.inc'),inc)==src(O/'VESTIBULAR_C'/(name+'.inc'))
 assert src(j/(name+'_observations.csv'))==src(O/'VESTIBULAR_C'/(name+'_observations.csv'))
 src(j/(case+'.pwl.inc'),pwl)
 for fn,h in modelhash.items():
  b=src(j/fn,h)
  if n==313:put(fn,b)
b=src(T/'f.pwl.inc',parents[313][4]);put('f.pwl.inc',b)
inputs=[]
groups=re.findall(r'(?ms)^V(\w+) (\w+) 0 PWL\(\n(.*?)^\+ \)',b.decode())
external={f'{k}_stone_z_{i}_input' for k in 'rl' for i in range(3)}
assert len(groups)==6 and {x[1] for x in groups}==external
for name,node,text in groups:
 vals=list(map(float,text.replace('+ ',' ').split()))
 assert len(vals)==10002 and all(map(math.isfinite,vals)) and name==node
 times,acc=vals[::2],vals[1::2]
 assert times[0]==0 and times[-1]==5 and all(x<y for x,y in zip(times,times[1:]))
 inputs.append(['f',313,parents[313][2],parents[313][4],node,len(times),min(acc),max(acc)])
table('inputs.csv','case prior_ordinal freeze_sha256 PWL_sha256 channel points min max',inputs)
s,t=[src(O/f'VESTIBULAR_C/Z_{x}.inc').decode() for x in ['SIGMA','THETA']]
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
e2=src(X/'E2.inc','7f6a717b524263e1231ee56b49e6186bca126f9458ffba582ead836f8389aaf0').decode()
assert e2.encode()==src(O/'E2_X_CDIR_STAGE/02_f/native/E2.inc')
assert len(body('cdir185',e2).splitlines())==156
deck=s+t+e2[e2.index('.subckt cdir185 '):]
put('E3.inc',deck.encode())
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
dev=flat(deck);shared_dev=flat(common)
assert hashlib.sha256(json.dumps(dev,sort_keys=True).encode()).hexdigest()=='c56b8763c3a09570a2ef6c6e8f0573824fabe31f97758d84c82f379aa2563543'
old={}
for name in ['SIGMA','THETA']:
 for k,(ends,tail) in flat(src(O/f'VESTIBULAR_C/Z_{name}.inc').decode()).items():
  val=([remap(rename(n) if name=='THETA' else n) for n in ends],tail)
  if k in old:assert val==old[k] and k in shared_dev
  old[k]=val
assert all(dev[k]==v for k,v in old.items()),[(k,v,dev[k]) for k,v in old.items() if dev[k]!=v][:2]
assert all('.xcd.' in k or '.xbias_cd.' in k for k in dev.keys()-old.keys())
assert collections.Counter(x[0] for x in dev)==dict(n=2630,r=1111,c=2164,b=50,v=36)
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
 for raw,unit,meta in readcsv(src(O/f'VESTIBULAR_C/Z_{name}_observations.csv')):
  adjust=lambda z:remap(rename(z) if name=='THETA' else z)
  key=adjust(raw);value=unit,adjust(meta)
  if key in cols:
   assert cols[key]==value and name=='THETA'
   assert key=='time' or (key[2:-1] in ({y for u,_ in shared_dev.values() for y in u}|external) if unit=='V' else (key[3:-5] if key.startswith('i(@') else key[2:-1]) in shared_dev)
  cols[key]=value;mapping.append([name,raw,key,unit])
assert len(cols)==1334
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
assert len(cols)==1472
for key,(unit,meta) in cols.items():
 if unit=='V':assert key[2:-1] in nodes or key[2:-1] in external,key
 elif key.startswith('i(@'):
  d=key[3:-5];assert dev[d][0]==meta.split(),(key,dev[d][0],meta)
  for n in dev[d][0]:assert n=='0' or 'v('+n+')' in cols,(key,n)
 elif unit=='A':assert key[2:-1] in dev,key
order=sorted(cols,key=lambda k:('sVA'.index(cols[k][0]),k))
table('observations.csv','candidate_raw_name unit node_or_DGSB',([k,*cols[k]] for k in order))
def commands(names):return ''.join('save '+(n[2:-1] if n.startswith('i(@') else n)+'\n' for n in names)
for case in ('f',):
 text=f"""* E3_Z_CDIR_{case} offline candidate, isolated staging only
.include "c05_ekv26_typ.lib"
.include "E3.inc"
.include "{case}.pwl.inc"
.temp 20
.options klu method=gear reltol=1e-5 abstol=1e-16 trtol=1
.tran 5e-06 5.0 0 0.000125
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
 put('E3_Z_CDIR_'+case+'.cir',text.encode())
# Recheck interface ownership without using the observer projection as the circuit.
def topnodes(which):
 vals=flat(src(O/f'VESTIBULAR_C/Z_{which}.inc').decode())
 return {rename(z) if which=='THETA' else z for u,v in vals.values() for z in u if '.' not in z}
shared=topnodes('SIGMA')&topnodes('THETA')
assert all(z in {y for u,v in shared_dev.values() for y in u} for z in shared),shared
assert sum(d.startswith('v.') and d.endswith('.vreverse_src') for d in dev)==18
for k in 'lr':
 for kind,size in [('aqb',15),('p',6)]:
  target=('xy_xplus_' if k=='r' else 'xy_xminus_')+kind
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
  refs=[dom+'_'+w if dom.startswith('xy_x') else w+'_'+dom for w in ['rail','rest','mid','thr','por']]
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
for n in parents:
 row=parents[n];d=O/row[1]/"native";src(d/'READY_OP.raw')
 vv,types=opdata(d/'READY_OP.raw')
 gate=json.loads(src(d/'OP_CHECK.json'))
 assert all(gate['gates'].values())
 assert all(vv[k]==x for k,x in gate['values'].items())
 is_sig=n<310
 adapted={remap(k if is_sig else rename(k)):v for k,v in vv.items()}
 sel=[z for z in rules if z[0]!='cd' and (z[0].startswith('xy_x') or ((z[0] in ('full','open','restored'))==is_sig))]
 # Same declarative predicate implementation, filtered to actual source domains.
 res=op_check.evaluate(adapted,sel)
 assert len(res)==(65 if is_sig else 154) and all(res.values())
 order=json.loads(src(d/'archive/FORMAT.json'))['names']
 assert all(remap(k if is_sig else rename(k)) in expected for k in order)
 assert all(types[k]==expected[remap(k if is_sig else rename(k))] for k in order if k!='time')
 history.append([row[0],n,row[2],len(order),len(gate['gates']),len(res),'PASS'])
table('PARENT_OP.csv','identity ordinal FREEZE_SHA256 raw_names original_checks mapped_checks offline_replay',history)
for case in ('f',):
 script=(root/f'E3_Z_CDIR_{case}.cir').read_text()
 assert script.count('\nrun accepted.raw\n')==1 and script.count('\nop\n')==1
 a,b=script.split('delete all\n')
 assert len(re.findall(r'(?m)^save @',a))==250
 saves=[k.split()[1] for k in b.splitlines() if k.startswith('save ')]
 assert len(saves)==1471 and {'i('+k+')' if k.startswith('@') else k for k in saves}==set(expected)-{'time'}
 assert not re.search(r'(?im)^\.(ic|nodeset)\b|\buic\b',script+deck)

controls=lambda b:[l for l in b.decode().splitlines() if l.startswith(('.temp ','.options ','.tran ','pre_osdi ','set '))]
assert controls(script.encode())==controls(src(T/'f.cir'))==controls(src(O/parents[313][1]/'native/BENCH.cir'))
cols_sha=hashlib.sha256(json.dumps(cols,sort_keys=True).encode()).hexdigest()
assert cols_sha=='b21499875c06c259de59661cda83d089df3347cfa4a54e4978f27c26beb16e1e'
bound=ctypes.CDLL('libzstd.so.1').ZSTD_compressBound
bound.argtypes=[ctypes.c_size_t];bound.restype=ctypes.c_size_t
cap=lambda rows:4+32768+1472*bound(rows*8)
assert cap(666)<=8000000<cap(667)
index=dict(first_row=10**8-1,rows=656,raw_payload_sha256='0'*64,columns=[[10**11-1,bound(656*8)]]*1472,roundtrip_sha256='0'*64)
ix=len(json.dumps(index,separators=(',',':')).encode());assert ix<=32768
prefix='gpt/thermal-g3/v6/2026-12-14/vestibular-e/e3-z-cdir-g270-v1/'
names=[f'block-{i:06}.bin' for i in range(2048)]+['transport.bin','admission.json']+[f'meta-{i:06}.bin' for i in range(48)]+['INDEX.json']
keys=[prefix+'00_storage_probe/'+v for v in ['block-000000.bin','meta-000000.bin','INDEX.json']]
keys.extend(prefix+'01_f/'+k for k in names)
extended=keys+[prefix+f'01_f/block-{i:06}.bin' for i in range(2048,3072)]
for a,n in [(keys,2102),(extended,3126)]:
 assert len(a)==len(set(a))==n
 put('E3_KEYS_%d.txt'%n,('\n'.join(a)+'\n').encode())
budget=dict(stage='offline candidate only',starts_added=0,base_ordinal=322,OP_gates=len(rules),domains=18,
   per_case_cards=dict(collections.Counter(d[0] for d in dev),PWL=6),columns=len(cols),Id=250,volts=1203,source_I=18,time=1,
   stride=1472*8,rows=656,block_bound=cap(656),max_guaranteed_rows=666,bound_at_max=cap(666),bound_at_667=cap(667),
   index_budget=32768,index_estimate=ix,keys=len(keys),extended=len(extended),data_slots_per_case=2048,meta_slots_per_case=48,
   signed=False,prior_OP_sources=len(history),native_E3='UNMEASURED')
put('BUDGET.json',(json.dumps(budget,indent=2)+'\n').encode())
table('provenance.csv','file sha256',sorted(refs.items()))
