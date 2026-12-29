import csv, json, hashlib, collections, re, os, shutil
from pathlib import Path
w=Path('/workspace');D=w/'shared/downloads';B=w/'output/E2_X_CDIR_STAGE';N=B/'02_f/native';U=w/'output/E2_X_CDIR_OFFLINE'
OUT=Path('/tmp/E2_F_CONTRACT_319/result');OUT.mkdir(parents=True,exist_ok=True)
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
read=lambda p:json.loads(p.read_bytes())
def csvr(p):return list(csv.DictReader(p.open(encoding='utf-8-sig')))
def save(name,heads,rows):
 with (OUT/name).open('w',encoding='utf-8-sig',newline='') as f:
  wr=csv.writer(f);wr.writerow(heads.split());wr.writerows(rows)
F=sha(B/'FREEZE.json');assert F=='69496813e3cf30b80a31ad6c663b8faa26ef2b4329be1e6f9555072a0f246273'
ident=read(B/'FREEZE.json')['identity'];assert all(sha(w/k)==v for k,v in ident.items())
sources=[(k,v,'frozen') for k,v in ident.items()]
for k in ['E2.inc','BENCH.cir','observations.csv','bindings.csv','incidence.csv','f.pwl.inc','ekv26_linux.osdi','c05_ekv26_typ.lib','score.py','supply.csv']:
 assert sha(N/k) in ident.values()
 sources.append((str((N/k).relative_to(w)),sha(N/k),'staged'))
for i,case in enumerate(['01_S','02_f','03_r'],317):
 z=B/case;v=read(z/'VERIFIED.json')
 assert v['freeze']==F and v['ordinal']==i and v['score_sha']==sha(z/'native/scores/SCORE.json') and v['raw']['final_archive_roundtrip_verified']
 for k in ['VERIFIED.json','STARTS.jsonl','native/scores/SCORE.json','native/OP_CHECK.json','native/archive/FIRST.json']:
  sources.append((str((z/k).relative_to(w)),sha(z/k),'baseline'))
va=w/'TheLiying-cloudtest/THERMAL-G3_actual_host/execution/thermal_g3_q1/backend/ekv_src/ekv26.va'
for p in [va,D/'E0_E1_316.md',D/'E2_318_319_recovery_edges.csv',D/'E2_R_319_partition.csv',w/'TheLiying-cloudtest/docs/MOTHER_PRINCIPLES.md',B/'FREEZE.json']:
 sources.append((str(p.relative_to(w)),sha(p),'reference'))
save('sources.csv','path_relative_to_workspace sha256 role',sources)
cards={r['device']:r for r in csvr(N/'incidence.csv')};assert len(cards)==4433
obs={r['candidate_raw_name']:r['node_or_DGSB'] for r in csvr(N/'observations.csv')}
assert len(obs)==1312 and len(csvr(U/'OP_GATES.csv'))==222
assert set(obs)==set(n for n,unit in read(N/'archive/FIRST.json')['columns'])
s=read(N/'scores/SCORE.json');op=read(N/'OP_CHECK.json')['values']
def V(n):return 0 if n=='0' else op['v('+n+')']
def pins(r):return r['terminals'].split()
def geo(r):
 model,ww,ll=r['parameters'].split()
 return (model,round(float(ww[2:])*1e6,6),round(float(ll[2:])*1e6,6))
def key(d):return 'i(@'+d+'[id])'
def canonical(v):return hashlib.sha256(json.dumps(v,sort_keys=True,separators=(',',':')).encode()).hexdigest()
base='n.xcd.nfr_full_cdw12f_'
nets=['sf_aqb','sr_aqb','tf_aq','tr_aq','xcd.fr_full_cdw12f_hcg']
def gate_list(db,n):
 return sorted((k,geo(r)) for k,r in db.items() if k.startswith('n') and pins(r)[1]==n)
save('fanout.csv','node device terminal_indices_1based DGSB_or_nodes parameters',[[n,k,' '.join(str(i+1) for i,a in enumerate(pins(r)) if a==n),r['terminals'],r['parameters']] for n in nets for k,r in cards.items() if n in pins(r)])
lib=(N/'c05_ekv26_typ.lib').read_text()
def num(m,k):
 v=re.search(r'\b'+k+r'=([^\s]+)',lib.split('.model '+m+' ')[1].split(')')[0])[1]
 return float(v[:-1])*{'u':1e-6,'m':1e-3,'p':1e-12}[v[-1]]
decisions={'f_cut_sigma':[('hsf_sw','rail_cd','rail_cd',1873)],'f_cut_theta':[('st_mp','0','0',1932),('kp','0','rest_cd',1940)],'f_cut_shunt':[('kh','0','rest_cd',1939)]}
def check(db,table):
 assert len(table)==1312
 assert set(x[3:-5] for x in table if x.startswith('i(@'))==set(s['channels'])
 for k,v in table.items():
  if k.startswith('i(@'):
   assert db[k[3:-5]]['terminals']==v and all(n=='0' or 'v('+n+')' in table for n in v.split())
check(cards,obs)
contacts=[];loads=[];audit=[];budget=[];traces=[]
for case,terms in decisions.items():
 db=cards.copy();table=obs.copy();added=[];touched=[]
 for k,off,short,line in terms:
  dev=base+k;r=cards[dev];d,g,src,body=pins(r);m,width,length=geo(r)
  assert (N/'E2.inc').read_text().splitlines()[line-1].split()[0]==dev.split('.')[-1]
  assert g in nets and V(body)>=0 and V(short)>=0
  new=' '.join((d,off,src,body));dg=' '.join((short,g,short,body))
  name=base+'dummy_'+k;assert name not in db
  db[dev]=dict(r,terminals=new);db[name]=dict(r,device=name,terminals=dg,origin='proposed_dummy')
  added.append(name);touched.append(dev);table[key(dev)]=new
  contacts.append([case,line,dev,r['terminals'],new,name,dg,r['parameters'],key(dev)])
  we=width+num(m,'DW')*1e6;le=length+num(m,'DL')*1e6
  cox=num(m,'COX')*we*le*1e3;cgd=num(m,'Cgdo')*we*1e9;cgs=num(m,'Cgso')*we*1e9;cgb=num(m,'Cgbo')*le*1e9
  loads.append([case,k,g,width,length,we,le,cox,cgd,cgs,cgb,cox+cgd+cgs+cgb,V(d),V(src),V(short),cgd*(V(d)-V(short))+cgs*(V(src)-V(short))])
  ch=s['channels'][dev];q=ch['injected_C']
  traces.append([case,k,ch['reverse'],ch['zero'],ch['vgs_min'],ch['vgs_max'],ch['peak_A']*1e6,q['absolute']*1e9,q['net']*1e9])
 check(db,table)
 assert {k for k in obs if table[k]!=obs[k]}=={key(k) for k in touched}
 for n in nets:
  def sig(data):return sorted(x[1] for x in gate_list(data,n))
  assert sig(db)==sig(cards)
  audit.append([case,n,len(sig(cards)),len(sig(db)),sum(y*z for m,y,z in sig(cards)),sum(y*z for m,y,z in sig(db)),','.join(k for k,_ in gate_list(db,n)),'UNMEASURED'])
 assert {k for k in cards if db[k]!=cards[k]}==set(touched)
 assert set(db)-set(cards)==set(added)
 assert {n for x in db.values() for n in pins(x)}=={n for x in cards.values() for n in pins(x)}
 count=collections.Counter(geo(db[k])[0] for k in added)
 budget.append([case,len(touched),len(added),52+count['pch'],57+count['nch'],1890+len(added),len(db)+6,len(table),len(s['channels']),len(csvr(N/'supply.csv')),canonical(db),canonical(table)])
 for name in added:del db[name]
 for dev in touched:db[dev]=cards[dev];table[key(dev)]=obs[key(dev)]
 assert db==cards and table==obs
save('contacts.csv','case E2_inc_line target original_DGSB candidate_DGSB dummy dummy_DGSB params Id_column',contacts)
save('load.csv','case target parent W_um L_um Weff_um Leff_um WLcox_fF Cgd_ov_fF Cgs_ov_fF Cgb_ov_fF geometry_scale_fF OP_D_V OP_S_V dummy_DS_V OP_delta_overlap_dummy_minus_original_fC',loads)
save('paths318.csv','case target reversed_rows zero_rows vgs_min_V vgs_max_V peak_abs_uA abs_nC net_nC',traces)
save('fanout_after.csv','case node gates_before gates_after WL_um2_before WL_um2_after all_gate_devices_after dynamic_equivalence',audit)
save('counts.csv','case changed_gates dummy_added cd_P cd_N total_MOS all_cards_including_6_PWL planned_columns original_Id supply_domains abstract_connectivity_sha256 abstract_observations_sha256',budget)
for p in ['E2_318_319_recovery_edges.csv','E2_R_319_partition.csv']:shutil.copyfile(D/p,OUT/p)
receipt=dict(scope='OFFLINE_ONLY',candidate_netlists=0,native_starts_added=0,base_ordinal=319,base_freeze=F,frozen_matches=len(ident),baseline_cases=[317,318,319],existing_Id=250,OP=222,reference_nodes_unchanged=True,gate_geometry_matched=True,abstract_reversal_exact=True,all_untargeted_cards_unchanged=True,dynamic_equivalence='UNMEASURED',structural_scope='in-memory projected incidence and observation metadata, not simulator elaboration',baseline_graph=canonical(cards),baseline_observations=canonical(obs))
(OUT/'AUDIT.json').write_text(json.dumps(receipt,indent=2))
print(receipt)
save('decision.csv','候选 受控变量 仍需观测的输入 主要终点 可支持的最窄结论 禁止外推 状态',[
['f_cut_sigma','仅 hsf_sw 栅接 rail_cd','sf_aqb、tf_aq、sr_aqb、hc_f、hc_r','有效 q 与 drive、负载各自变化','匹配 Σ 写入的条件必要性','空间输入全断、任意方向、历史存储本身唯一必要','UNMEASURED'],
['f_cut_theta','st_mp 与 kp 栅接 0','tf_aq 本地输出、hs_f、hc_f、写入过程','有效 q 与 drive、负载各自变化','整个 Θ_f 读口的条件必要性','单独 st_mp 的贡献','UNMEASURED'],
['f_cut_shunt','仅 kh 栅接 0','两历史、hcb/hcg、kp、首次 q 与早期 sh1','机会后新增 q、膜净电荷和带载分列','分流对同读窗再发或模拟再积分的影响','sh1 独自充分、普遍不应期','UNMEASURED']])
