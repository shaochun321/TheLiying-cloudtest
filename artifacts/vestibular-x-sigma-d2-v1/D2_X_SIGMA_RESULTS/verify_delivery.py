"""Read-only validation of the three native jobs. Write delivery tables outside the frozen tree."""
from pathlib import Path
import csv,hashlib,json,numpy as np
O=Path(__file__).resolve().parent
D=O.parent/'VESTIBULAR_D_X'
F='455ad62510ef1e718840924a1b91207cada2687589e576727cff20f85276d8ad'
def sha(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def get(p):return json.loads(p.read_bytes())
def lines(p):return [json.loads(l) for l in p.read_text().splitlines() if l.strip()]
def table(file,rows):
 with (O/file).open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
assert sha(D/'OFFLINE_FREEZE.json')=='7798c75ac14ff5a67623bc2f8568342c6f3adbd40dc76c38a7bed828a8838cf7'
assert sha(D/'FREEZE.json')==F and get(D/'FINISHED.json')==dict(total=303,freeze=F)
for k,h in get(D/'FREEZE.json').items():assert sha(D.parent.parent/k)==h,k
ledger=[];stat=[];markers=[];lookup=[];last=0
for n,c in enumerate(['Rp','Rm','S'],301):
 p=D/f'{n-300:02}_{c}';j=p/'native';a=j/'archive'
 tag=dict(experiment='D2_X_SIGMA_'+c,ordinal=f'ordinal #{n}',FREEZE_SHA256=F)
 start,=lines(p/'STARTS.jsonl');assert start['total']==n and start['run']=='X_SIGMA_'+c and start['freeze']==F and start['timestamp']>last
 op=get(j/'OP_CHECK.json');first=get(j/'FIRST.json');v=get(j/'VERIFIED.json');w=get(j/'WINDOWS.json')
 assert sha(j/'FREEZE.json')==F==v['freeze'] and sha(j/'WINDOWS.json')==v['windows_sha']
 assert op['gates']==first['gates'] and len(op['gates'])==65 and all(op['gates'].values())
 assert len(first['columns'])==468 and first['V']['count']==396 and first['A']['count']==71
 assert get(j/'EXIT.json')['code']==0 and not get(j/'DIAGNOSTICS.json')['fatal']
 raw=v['raw'];N=raw['complete_records']
 assert raw==get(a/'RAW_IDENTITY.json')==get(j/'ARCHIVED.json')
 assert raw['final_archive_roundtrip_verified'] and raw['header_count_consistent'] and raw['variables']==468 and raw['last_time_s']==2.4 and raw['trailing_bytes']==0
 assert raw['original_raw_bytes']==(a/'FINAL_HEADER.bin').stat().st_size+N*3744
 times=np.r_[0.,np.fromfile(j/'accepted_order.bin',dtype='d,d,u1')['f0']]
 assert len(times)==N and np.all(np.diff(times)>0) and times[-1]==2.4
 r=lines(a/'COS.jsonl');b=lines(a/'BLOCKS.jsonl');tr=lines(p/'transport.jsonl')
 assert len(r)==len(b)==v['blocks'] and all(x['http']==200 and x['attempt']==1 for x in tr if 'method' in x)
 last=tr[-1]['timestamp'];counter=0
 for i,(link,idx) in enumerate(zip(r,b)):
  key=link['key'];assert key.endswith(f'/{p.name}/block-{i:06}.bin')
  assert idx['first_row']==counter and len(idx['columns'])==468 and idx['raw_payload_sha256']==idx['roundtrip_sha256']
  counter+=idx['rows']
  log=[x for x in tr if x['key']==key]
  assert [x['method'] for x in log if 'method' in x]==['PUT','GET','GET']
  assert sum(x.get('verified',False) and x['sha256']==link['sha256'] and x['bytes']==link['bytes'] for x in log)==2
  lookup.append(dict(**tag,first_row=idx['first_row'],rows=idx['rows'],payload_SHA256=idx['raw_payload_sha256'],key=key,object_SHA256=link['sha256'],object_bytes=link['bytes']))
 assert counter==N and get(j/'REMOTE.jsonl')==v['index']
 assert all(x['rows']==N for x in w['mode_audit'].values()) and len(w['mode_audit'])==24
 data=lines(j/'resources.jsonl')
 ledger.append(dict(**tag,points=N,columns=468,end_s=times[-1],blocks=len(b),raw_bytes=raw['original_raw_bytes'],raw_SHA256=raw['reconstructed_raw_sha256'],windows_SHA256=v['windows_sha'],cos_index=v['index']['key'],cos_index_SHA256=v['index']['sha256'],OP_passed=65,first_max_abs_V=abs(first['V']['signed']),first_max_abs_A=abs(first['A']['signed']),min_free_GiB=min(x['free'] for x in data)/2**30,min_ram_GiB=min(x['ram'] for x in data)/2**30,mode_reverse_samples=sum(x['reverse'] for x in w['mode_audit'].values()),native='COMPLETE',archive='VERIFIED'))
 for k,events in w['events'].items():
  for e in events:
   gate=isinstance(e,list);on=e if gate else e['start'];off=[None,None] if gate or not e['end'] else e['end']
   markers.append(dict(**tag,channel=k,start_left=on[0],start_right=on[1],end_left=off[0],end_right=off[1],effective=None if gate else e['effective']))
 for arm,x in w['arms'].items():
  for key,inp in x['input'].items():
   lo,hi=inp['time']
   for d in 'fr':
    y=x[d][key]
    def count(f):return sum(e['effective'] and lo<=e['start'][1]<=hi for e in w['events'][f+'_'+d+'_'+arm])
    stat.append(dict(**tag,arm=arm,window=key,head=d,first_s=lo,last_s=hi,diff_min_V=inp['diff_V'][0],diff_max_V=inp['diff_V'][1],I800_min_A=(inp['I800'] or [None,None])[0],I800_max_A=(inp['I800'] or [None,None])[1],q=count('q'),p=count('p'),pb=count('pb'),delta_L_peak_V=y['delta_L'][1],abs_delta_L_peak_V=max(map(abs,y['delta_L'])),C_peak_C=y['cap_C'],Q_R_C=y['Q_R']['trapezoid'],Q_ota_C=y['Q_ota']['trapezoid'],Q_drive_C=y['Q_drive']['trapezoid']))
 if n<303:
  print(tag,w['events']['q_'+w['target']+'_full'][-1],w['arms']['full']['input']['stable0']['I1'],w['arms']['full']['input']['stable0']['I2'])
 print('resources',ledger[-1]['min_free_GiB'],ledger[-1]['min_ram_GiB'])
for name,rows in [('LEDGER',ledger),('WINDOWS',stat),('EVENTS',markers),('RAW_BLOCKS',lookup)]:table(name+'.csv',rows)
print('totals',sum(x['points'] for x in ledger),sum(x['raw_bytes'] for x in ledger),len(lookup))
