from pathlib import Path
import zipfile,json,hashlib
p=Path(__file__).resolve().parent
D=p.parent/'VESTIBULAR_D'
def read(f):return json.loads(f.read_bytes())
def sha(data):return hashlib.sha256(data).hexdigest()
files={}
summary={}
for n in ['01_xy','02_minus_xy_R1','03_TplusZ_R1']:
 j=D/n/'native'
 v=read(j/'VERIFIED.json')
 w=read(j/'WINDOWS.json')
 assert v['raw']['final_archive_roundtrip_verified'] and v['raw']['header_count_consistent']
 assert sha((j/'WINDOWS.json').read_bytes())==v['windows_sha']
 assert v['freeze']==read(j.parent/'STARTS.jsonl')['freeze']
 assert v['blocks']==len((j/'archive/COS.jsonl').read_text().splitlines())
 assert v['blocks']==len((j/'archive/BLOCKS.jsonl').read_text().splitlines())
 if n=='03_TplusZ_R1':
  z=read(p/'TplusZ_corrected.json')
  assert w['events']==z['events'] and w['station_overlap']==z['station_overlap']
  for a in ('full','open','restored'):
   for dr in 'fr':
    for key in ('whole','tail','rest','pre'):
     assert w['arms'][a][dr][key]['delta_L']==z['arms'][a][dr][key]['delta_L']
  print('common',w['arms']['full']['common'],z['arms']['full']['common'])
 summary[n]=v
 for name in ['COMPLETED.json','DIAGNOSTICS.json','EXIT.json','FIRST.json','VERIFIED.json','WINDOWS.json','BENCH.cir','solver.log','archive/COS.jsonl','archive/BLOCKS.jsonl','archive/FINAL_HEADER.bin','archive/FORMAT.json','archive/RAW_IDENTITY.json']:
  files[n+'/'+name]=(j/name).read_bytes()
 files[n+'/STARTS.jsonl']=(j.parent/'STARTS.jsonl').read_bytes()
for name in ('D_REQUEST.md','Z_SIGMA.inc','measure.py','MODEL.json','FREEZE.json','FREEZE_R1.json','Z_SIGMA_observations.csv'):
 files['frozen/'+name]=(j/name).read_bytes()
for name in ('FINISHED.json','series.log'):
 files['queue/'+name]=(D.parent/'VESTIBULAR_D_R1'/name).read_bytes()
for n in ['VESTIBULAR_D_XY_REVIEW','VESTIBULAR_D_MINUS_REVIEW']:
 for name in ['first_review.json','first_edges.csv','review.py','fetch.py']:
  files[n+'/'+name]=(p.parent/n/name).read_bytes()
files['298/STARTS.jsonl']=(D/'02_minus_xy/STARTS.jsonl').read_bytes()
files['298/EXIT.json']=(D/'02_minus_xy/native/EXIT.json').read_bytes()
files['298/ABORT.jsonl']=(D/'ABORT.jsonl').read_bytes()
files['298/blocks.jsonl']=(D/'02_minus_xy/native/archive/BLOCKS.jsonl').read_bytes()
(p/'identities.json').write_text(json.dumps(summary,indent=2))
for f in p.iterdir():
 if f.suffix in ('.md','.json','.csv','.py','.png'):files[f.name]=f.read_bytes()
assert not any(b'q-signature'+b'=' in data for data in files.values())
files['SHA256SUMS']=''.join(sha(data)+'  '+name+'\n' for name,data in sorted(files.items())).encode()
out=p/'VESTIBULAR_D_ANALYSIS.zip'
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED) as z:
 for k,data in files.items():z.writestr(k,data)
with zipfile.ZipFile(out) as z:
 assert z.testzip() is None
 for line in z.read('SHA256SUMS').decode().splitlines():
  h,n=line.split('  ',1);assert h==sha(z.read(n))
print(len(files),out.stat().st_size,sha(out.read_bytes()))
