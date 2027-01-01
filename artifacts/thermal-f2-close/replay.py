"""Read the preserved event files, no COS or solver. Python 3."""
import csv,json
from pathlib import Path
from collections import defaultdict
root=Path(__file__).resolve().parent
def read(n,k):
 return json.loads((root/str(n)/'native/scores'/(k+'.json')).read_bytes())
def save(f,rows):
 with (root/f).open('w',encoding='utf-8-sig',newline='') as h:
  w=csv.writer(h); w.writerows(rows)
arms=['12f','12r','23f','23r']
directions=['B→A','A→B','A→C','C→A']
g={'A':'gw2','B':'gw1','C':'gw3'}
cp=read(333,'COMPARE')
assert cp['valid'] and cp['distinguishable_by_predeclared_address_pattern']=='OBSERVED'
samples=[['ordinal','collector_number','start_s','exit_s','G0_BAC','Sigma_aq','Theta_aq','Cdir_aq','Sigma_in','Sigma_out','Cdir_in','Cdir_out']]
outputs=[['ordinal','case','Cdir_op_p','Cdir_q','Sigma_q','Theta_q','positive_peak_V','negative_peak_V','directional_pair','tail']]
release=[['ordinal','arm','direction','sender_aq_exit_s','Cdir_aq_exit_s','receiver_aq_exit_s','Cdir_hold_s','Cdir_in_both_on_entry','p_inside_both','exit_order']]
patterns=defaultdict(set)
for n in (328,329,330,331,333):
 e=read(n,'EVENTS');p=read(n,'PAIR')
 def windows(key):
  v=[j for j in e[key] if j['s']>9]
  assert len(v)%2==0 and all(j['rising']==(i%2==0) for i,j in enumerate(v)),key
  return [(a['s'],b['s']) for a,b in zip(v[::2],v[1::2])]
 def states(tags,t):
  return ''.join('1' if any(a<=t<b for a,b in windows(k+'_op_aq')) else '0' for k in tags)
 def counts(prefix,suffix):
  return [len(windows(prefix+a+suffix)) for a in arms]
 def roles(mask):
  return [int(mask[0])+int(mask[3]),int(mask[1])+int(mask[2])]
 ent=counts('cdw','_op_p')
 cmp=cp['cases'][p['case']]
 assert ent==cmp['entry_counts'] and counts('cdw','_q')==cmp['q_counts']
 outputs.append([n,p['case'],''.join(map(str,ent)),*(str(counts(k,'_q')) for k in ['cdw','sgw','thw']),p['loads']['pos']['peak_V'],p['loads']['neg']['peak_V'],p['directional_pair'],p['local_recovery']])
 pstop=windows('gw2_op_p')[0][1];aqstop=windows('gw2_op_aq')[0][1]
 for i,(a,b) in enumerate(windows('gw2_col_q'),start=1):
  if not pstop<a<b<aqstop:continue
  G=states(['gw1','gw2','gw3'],b)
  S,T,C=[states([prefix+arm for arm in arms],b) for prefix in ['sgw','thw','cdw']]
  samples.append([n,i,a,b,G,S,T,C,*roles(S),*roles(C)])
  patterns[S,C].add(n)
 for k,ct,label in zip(arms,ent,directions):
  if not ct:continue
  s0,s1=windows(g[label[0]]+'_op_aq')[0];d0,d1=windows(g[label[-1]]+'_op_aq')[0]
  y0,y1=windows('cdw'+k+'_op_aq')[0];p0,p1=windows('cdw'+k+'_op_p')[0]
  release.append([n,k,label,s1,y1,d1,y1-y0,max(s0,d0)<=y0<min(s1,d1),max(s0,d0)<=p0<p1<=min(s1,d1),s1<y1<d1])
save('A_samples.csv',samples)
save('five_cases.csv',outputs)
save('release.csv',release)
print('Samples, patterns and shared patterns:',len(samples)-1,len(patterns),[(k,sorted(v)) for k,v in patterns.items() if len(v)>1])
print('Cases:',outputs[1:])
print('Exit order:',sum(x[-1] for x in release[1:]),len(release)-1,release[-1])

