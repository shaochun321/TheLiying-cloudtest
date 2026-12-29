from pathlib import Path as P
import numpy as np, csv,json,hashlib,os,collections,re,zipfile,ctypes,subprocess
D=P(__file__).resolve().parent
W=P('/workspace');O=W/'output';C=O/'VESTIBULAR_C';X=O/'E2_X_CDIR_OFFLINE';T=O/'Z_THETA_BATCH1/inputs'
def sha(p):
 with open(p,'rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def digest(s):return hashlib.sha256(s).hexdigest()
def rd(p):return json.loads(p.read_bytes())
def csvread(p):return list(csv.DictReader(p.open(encoding='utf-8-sig')))
def table(n,h,rows):
 with (D/(n+'.csv')).open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f);h=h.split();w.writerow(h)
  for row in rows:
   assert len(row)==len(h),(row,h)
   w.writerow(row)
def save(n,x):(D/(n+'.json')).write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
def sources(tag,paths):table(tag+'_sources','path sha256',[(p,sha(p)) for p in sorted(set(paths))])
