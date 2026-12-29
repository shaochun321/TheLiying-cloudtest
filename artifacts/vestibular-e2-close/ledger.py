from common import *
import zstandard as zs,io
def logs(f):
 with zs.ZstdDecompressor().stream_reader(f.open('rb')) as stream:return [json.loads(b) for b in stream.read().splitlines()]
X0=O/'E2_X_CDIR_STAGE';A=O/'E2_F_ABLATION_STAGE'
z=W/'shared/downloads/E2_FORWARD.zip'
assert sha(z)=='c1e5b3418f183d641473254b2118264da2479c4b7a5f3f28b6214d6dc0c29326'
a=zipfile.ZipFile(z);assert a.testzip() is None
for line in a.read('SHA256SUMS').decode().splitlines():
 h,k=line.split('  ',1);assert digest(a.read(k))==h
paths=[z,W/'shared/downloads/RECOVERY_01_STAGE_D.md',O/'E2_F_CONTRACT_319/CONTRACT.md',A/'B_TO_C.jsonl']
rows=[];load=[];rec=[];pressure=[];evs=[];records=[];gate=[];dims={}
for n,p in enumerate([X0/'01_S',X0/'02_f',X0/'03_r',A/'01_cut_sigma',A/'02_cut_theta',A/'03_cut_shunt'],317):
 j=p/'native';r=j/'archive';v=rd(p/'VERIFIED.json');st=rd(p/'STARTS.jsonl');ex=rd(r/'EXIT.json')
 s=rd(j/'scores/SCORE.json');fr=sha(p.parent/'FREEZE.json');raw=v['raw']
 assert n==v['ordinal']==st['total'] and st['pid']==ex['pid'] and not ex['code']
 assert st['freeze']==fr==v['freeze'] and sha(j/'scores/SCORE.json')==v['score_sha']
 assert s['por_ok'] and len(s['supply'])==18 and len(s['channels'])==250
 assert raw==rd(r/'REBUILT.json')==rd(j/'ARCHIVED.json') and raw['accepted_order_time_verified'] and raw['final_archive_roundtrip_verified']
 assert raw['rows']==s['rows']==raw['accepted_order_rows']+1 and raw['columns']==1312 and raw['endpoint']==2.4
 assert v['index']['verified'] and sha(r/'FINAL_HEADER.bin')==raw['final_header_sha256']
 for f in [j/'OP_CHECK.json',r/'FIRST.json']:
  g=rd(f)['gates'];assert len(g)==222 and all(g.values())
 com,receipts,mon=[logs(r/(k+'.jsonl.zst')) for k in ('commits','receipts','monitor')]
 assert len(com)==len(receipts)==v['blocks']
 pos=0
 for i,(c,b) in enumerate(zip(com,receipts)):
  assert b['verified'] and c==b['record'] and c['slot']==i and c['first_row']==pos and b['key'].endswith('/block-%06d.bin'%i)
  pos+=c['rows'];records.append([n,i,c['first_row'],c['rows'],b['key'],c['object']['sha256'],c['raw_sha256']])
 assert pos==s['rows']
 paths.extend([p/'VERIFIED.json',p/'STARTS.jsonl',p.parent/'FREEZE.json',j/'scores/SCORE.json',j/'ARCHIVED.json',j/'OP_CHECK.json',*[r/f for f in ['FINAL_HEADER.bin','FIRST.json','REBUILT.json','EXIT.json','commits.jsonl.zst','receipts.jsonl.zst','monitor.jsonl.zst']]])
 rows.append([n,v['experiment'],st['pid'],fr,s['rows'],1312,2.4,len(com),raw['reconstructed_raw_sha256'],v['score_sha'],v['index']['key'],v['index']['sha256']])
 pressure.append([n,st['resources']['free'],min(m['free'] for m in mon),max(m['pending'] for m in mon),max(st['resources']['free']-m['free']-m['pending'] for m in mon),sum(c['object']['bytes'] for c in com)])
 if n!=317:
  assert digest(a.read(f'{n}/SCORE.json'))==v['score_sha'] if n!=319 else True
 if n==318:base=s
 for d in 'fr':
  def valid(k):return [e for e in s['events'].get(k,[]) if e['valid']]
  req=valid('theta.'+d+'.read'); events=[valid('cd.'+d+'.'+k) for k in ('q','op_p','op_aq')]
  for k,es in zip(('read','q','op_p','op_aq'),[req]+events):
   for e in es:evs.append([n,d,k,*e['start'],*(e['end'] or ['',''])])
  duration=lambda v:sum(e['end'][1]-e['start'][1] for e in v)*1000
  l=s['directions'][d]['windows']['all']['loads']['cd.'+d]
  load.append([n,d,len(req),*map(len,events),duration(events[1]),duration(events[2]),l['hi']*1e3,l['corrected_C']['net']*1e9,s['directions'][d]['tail_screen']])
 if n>319:
  delta=(s['supply']['cd']['mid']['hi']-base['supply']['cd']['mid']['hi'])*1000
  gate.append([n,delta,abs(delta)<=1,'UNMEASURED' if n<322 else 'local support only',s['ablation']['requests'][0]['count']])
 if n in (318,322):
  u=dict(np.load(io.BytesIO(a.read(str(n)+'/read.npz'))));t=u['t'];q=u['q']>u['rail_cd']*.5
  rise=np.where(np.diff(q.astype(int))==1)[0]+1;fall=np.where(np.diff(q.astype(int))==-1)[0]+1
  assert [t[i] for i in rise]==[e['start'][1] for e in valid('cd.f.q')]
  net=sum(u['I_'+k] for k in ('rm_mo','kh','sh1','dis','porm'))-(u['vm']-u['rest_cd'])/1e6
  for i,(start,off) in enumerate(zip(rise,fall)):
   end=rise[i+1] if i+1<len(rise) else len(t)
   k=next(k for k in np.flatnonzero((net[1:]>0)&(net[:-1]<=0))+1 if off<k<end and t[k]+.001<t[end-1] and np.all(net[k:t.searchsorted(t[k]+.001)]>0))
   rec.append([n,i+1,t[start],t[off],t[k-1],t[k],-min(u['I_sh1'][off:k+1])*1e6,u['op_at'][start],u['hs'][start]])
table('E2_ledger','ordinal experiment pid freeze rows columns endpoint blocks raw_sha score_sha index_key index_sha',rows)
table('E2_load','ordinal direction read q op_p op_aq p_ms hold_ms peak_mV resistor_corrected_nC tail_local',load)
table('E2_edges','ordinal direction signal start_lo start_hi end_lo end_hi',evs)
table('E2_gates','ordinal signed_mid_peak_delta_mV mid_gate_pass ruling q_inside',gate)
table('E2_blocks','ordinal slot first_row rows key object_sha raw_payload_sha',records)
table('RECOVERY_01','ordinal q on_s off_s recharge_lo_s recharge_hi_s peak_sink_uA op_at_V hs_V',rec)
table('pressure','ordinal start_free_B min_free_B max_pending_B max_other_delta_B compressed_B',pressure)
sources('E2',paths)
print(len(records),pressure)
