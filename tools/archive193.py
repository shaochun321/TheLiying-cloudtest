"""Lossless native RAW archive. Integer XOR/byte shuffle is storage encoding only.
New runtime sparse files are explicitly noncanonical; old RAW files are never touched.
"""
from pathlib import Path
from collections import OrderedDict
from collections.abc import Mapping
import ctypes,hashlib,json,os,re,struct
import numpy as np
import zstandard as zstd

def digest(b):return hashlib.sha256(b).hexdigest()
def save(p,obj):
 p=Path(p);q=p.with_suffix(p.suffix+'.tmp');q.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n');os.replace(q,p)
def header(path):
 with Path(path).open('rb') as f:
  h=b''
  while len(h)<2000000:
   l=f.readline();h+=l
   if l.strip()==b'Binary:':break
   if not l:raise ValueError('RAW header not complete')
 if not h.endswith(b'Binary:\n'):raise ValueError('RAW binary header missing')
 t=h.decode('latin1');nv=int(re.search(r'No. Variables:\s*(\d+)',t)[1]);n=int(re.search(r'No. Points:\s*(\d+)',t)[1])
 names=[p[1].lower() for line in t.split('Variables:\n',1)[1].splitlines() if len(p:=line.split())>=3 and p[0].isdigit()]
 assert len(names)==nv and len(set(names))==nv and 'complex' not in t
 return h,nv,n,names
def encode(block,nv):
 a=np.frombuffer(block,dtype='<u8').reshape(-1,nv);d=a.copy();d[1:]=a[1:]^a[:-1]
 return d.view('u1').reshape(len(a),nv,8).transpose(1,2,0).copy()
def decode_col(frame,n):
 b=zstd.ZstdDecompressor().decompress(frame,max_output_size=n*8)
 d=np.frombuffer(b,dtype='u1').reshape(8,n).T.copy().view('<u8').reshape(n)
 return np.bitwise_xor.accumulate(d).view('<f8')
def punch(fd,start,end):
 lo=((start+4095)//4096)*4096;hi=(end//4096)*4096
 if hi<=lo:return
 libc=ctypes.CDLL(None,use_errno=True);fn=libc.fallocate;fn.argtypes=[ctypes.c_int,ctypes.c_int,ctypes.c_longlong,ctypes.c_longlong]
 if fn(fd,3,lo,hi-lo)!=0:raise OSError(ctypes.get_errno(),'Verified new runtime page release failed')

class Archiver:
 def __init__(self,raw,directory,pack):
  self.raw=Path(raw);self.root=Path(directory)
  self.h,self.nv,self.declared,self.names=header(raw);self.off=len(self.h)
  self.root.mkdir(exist_ok=False)
  self.rows=max(512,min(4096,(8*1024*1024//(self.nv*8)//512)*512));self.block_bytes=self.rows*self.nv*8
  self.done=0;self.blocks=[];self.compressor=zstd.ZstdCompressor(level=3);self.last_time=None
  self.pack=pack;self.journal=(self.root/'BLOCKS.jsonl').open('x')
  (self.root/'INITIAL_HEADER.bin').write_bytes(self.h)
  save(self.root/'FORMAT.json',{'version':1,'codec':'Per column uint64 XOR predecessor, byte shuffle, zstd; exact inverse','source_runtime':str(raw),'runtime_is_sparse_NOT_original_RAW':True,'variables':self.nv,'names':self.names,'payload_offset':self.off,'block_rows':self.rows,'no_time_shift':True,'no_interpolation':True,'no_decimation':True})
 def append(self,block):
  n=len(block)//(self.nv*8);assert len(block)==n*self.nv*8 and n>0
  transform=encode(block,self.nv);entries=[]
  frames=[self.compressor.compress(col.tobytes()) for col in transform]
  self.pack.prepare_block(sum(map(len,frames)))
  for frame in frames:
   pos=self.pack.tell();self.pack.write(frame);entries.append([pos,len(frame)])
  self.pack.flush();os.fsync(self.pack.fileno());endpack=self.pack.tell()
  restored=np.empty((n,self.nv),dtype='<f8')
  for j,(off,size) in enumerate(entries):
   self.pack.seek(off);restored[:,j]=decode_col(self.pack.read(size),n)
  roundtrip=restored.tobytes();assert digest(roundtrip)==digest(block),'Stored frame roundtrip failed'
  self.pack.seek(endpack)
  rec={'first_row':self.done,'rows':n,'raw_payload_sha256':digest(block),'columns':entries,'roundtrip_sha256':digest(roundtrip)}
  self.journal.write(json.dumps(rec,separators=(',',':'))+'\n');self.journal.flush();os.fsync(self.journal.fileno())
  # Commit compressed bytes and journal before releasing only fully archived new runtime pages.
  start=self.off+self.done*self.nv*8
  self.blocks.append(rec);self.done+=n
  with self.raw.open('r+b') as f:punch(f.fileno(),start,start+len(block))
  if self.names[0]=='time':self.last_time=float(restored[-1,0])
 def poll(self,final=False):
  size=self.raw.stat().st_size;available=(size-self.off)//(self.nv*8)
  # Native fileEnd only revisits the header. Keep two blocks behind active append frontier.
  safe=available if final else max(0,available-2*self.rows)
  with self.raw.open('rb') as f:
   while safe-self.done>=self.rows or (final and safe>self.done):
    n=min(self.rows,safe-self.done);f.seek(self.off+self.done*self.nv*8);b=f.read(n*self.nv*8);assert len(b)==n*self.nv*8;self.append(b)
 def finish(self):
  self.poll(final=True);h,nv,declared,names=header(self.raw);assert len(h)==self.off and nv==self.nv and names==self.names
  (self.root/'FINAL_HEADER.bin').write_bytes(h)
  with self.raw.open('rb') as f:f.seek(self.off+self.done*self.nv*8);tail=f.read()
  (self.root/'TRAILING_BYTES.bin').write_bytes(tail)
  self.pack.flush()
  if self.done:os.fsync(self.pack.fileno())
  self.pack.close();self.journal.close()
  total=hashlib.sha256(h);payload=hashlib.sha256()
  with self.pack.open_reader() as f:
   for rec in self.blocks:
    a=np.empty((rec['rows'],self.nv),dtype='<f8')
    for j,(off,size) in enumerate(rec['columns']):f.seek(off);a[:,j]=decode_col(f.read(size),rec['rows'])
    b=a.tobytes();assert digest(b)==rec['raw_payload_sha256'];total.update(b);payload.update(b)
  total.update(tail)
  ident={'status':'NATIVE_RAW_BYTES_LOSSLESSLY_ARCHIVED','original_raw_bytes':self.raw.stat().st_size,'reconstructed_raw_sha256':total.hexdigest(),'row_order_payload_sha256':payload.hexdigest(),'variables':nv,'complete_records':self.done,'declared_points':declared,'trailing_bytes':len(tail),'header_count_consistent':declared==self.done and len(tail)==0,'last_time_s':self.last_time,'archive_pack_bytes':self.pack.size(),'runtime_file_is_not_canonical_RAW':True,'source_blocks_checked_before_page_release':True,'final_archive_roundtrip_verified':True,'interpolation':False,'time_shift':False,'arithmetic_on_scientific_values':False}
  save(self.root/'RAW_IDENTITY.json',ident);return ident

class ArchiveVectors(Mapping):
 def __init__(self,root,cache_bytes=128*1024*1024,pack_reader=None):
  self.pack_reader=pack_reader
  self.root=Path(root);self.fmt=json.loads((self.root/'FORMAT.json').read_text());self.names=self.fmt['names'];self.lookup={n:i for i,n in enumerate(self.names)}
  self.records=[json.loads(l) for l in (self.root/'BLOCKS.jsonl').read_text().splitlines()];self.n=sum(r['rows'] for r in self.records)
  self.cache=OrderedDict();self.limit=cache_bytes;self.size=0
 def __iter__(self):return iter(self.names)
 def __len__(self):return len(self.names)
 def __getitem__(self,name):
  if name in self.cache:self.cache.move_to_end(name);return self.cache[name]
  j=self.lookup[name];a=np.empty(self.n,dtype='<f8')
  stream=self.pack_reader() if self.pack_reader else (self.root/'native-columns.zstpack').open('rb')
  with stream as f:
   for r in self.records:
    off,sz=r['columns'][j];f.seek(off);a[r['first_row']:r['first_row']+r['rows']]=decode_col(f.read(sz),r['rows'])
  a.flags.writeable=False
  while self.cache and self.size+a.nbytes>self.limit:
   _,old=self.cache.popitem(last=False);self.size-=old.nbytes
  if a.nbytes<=self.limit:self.cache[name]=a;self.size+=a.nbytes
  return a

def restore(root,destination):
 root=Path(root);fmt=json.loads((root/'FORMAT.json').read_text());nv=fmt['variables'];hs=hashlib.sha256()
 with Path(destination).open('xb') as out,(root/'native-columns.zstpack').open('rb') as f:
  h=(root/'FINAL_HEADER.bin').read_bytes();out.write(h);hs.update(h)
  for line in (root/'BLOCKS.jsonl').read_text().splitlines():
   r=json.loads(line);a=np.empty((r['rows'],nv),dtype='<f8')
   for j,(off,size) in enumerate(r['columns']):f.seek(off);a[:,j]=decode_col(f.read(size),r['rows'])
   b=a.tobytes();assert digest(b)==r['raw_payload_sha256'];out.write(b);hs.update(b)
  b=(root/'TRAILING_BYTES.bin').read_bytes();out.write(b);hs.update(b)
 assert hs.hexdigest()==json.loads((root/'RAW_IDENTITY.json').read_text())['reconstructed_raw_sha256']

if __name__=='__main__':
 import sys
 assert sys.argv[1]=='restore';restore(sys.argv[2],sys.argv[3])
