import csv,numpy as np
def modes(data,table):
 with table.open(encoding='utf-8-sig') as f:
  pins={a['candidate_raw_name']:a['node_or_DGSB'].split() for a in csv.DictReader(f)}
 out={}
 for key,y in data.items():
  if not key.startswith('i(@'):continue
  d,g,s,b=pins[key]
  typ=1 if '_ota_m2[' in key else -1
  assert typ==1 or '_ota_m4[' in key or '_cp[' in key
  dv=typ*(data['v('+d+')']-data['v('+s+')'])
  assert np.isfinite(dv).all() and np.isfinite(y).all()
  out[key]=dict(D=d,S=s,TYPE=typ,min_V=float(dv.min()),max_V=float(dv.max()),reverse=int((dv<0).sum()),zero=int((dv==0).sum()),rows=len(y))
 assert len(out)==24
 return out
