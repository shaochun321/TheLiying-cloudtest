"""Reversible compression of scratch projections only. Keep complete NPY bytes."""
import sys,json,hashlib,zstandard as zstd,numpy as np,io
from pathlib import Path
def sha(data):return hashlib.sha256(data).hexdigest()
def pack(data):
 a=np.load(io.BytesIO(data))
 assert a.flags.c_contiguous and a.dtype==np.float64
 hdr=data[:-a.nbytes];d=a.view('<u8').copy()
 d[:,1:]^=d[:,:-1]
 transformed=d.view('u1').reshape(*a.shape,8).transpose(0,2,1).tobytes()
 return zstd.ZstdCompressor(level=4).compress(len(hdr).to_bytes(4,'little')+hdr+transformed)
def unpack(blob):
 raw=zstd.ZstdDecompressor().decompress(blob);n=int.from_bytes(raw[:4],'little')
 hdr=raw[4:4+n];d=np.frombuffer(raw[4+n:],dtype='u1').reshape(110,8,-1).transpose(0,2,1).copy().view('<u8')
 return hdr+np.bitwise_xor.accumulate(d,axis=1).tobytes()
def get(f):
 if f.exists():return f.read_bytes()
 return unpack(f.with_suffix('.npy.xzst').read_bytes())
if __name__=='__main__':
 r=json.loads((Path(__file__).resolve().parent/'replay/300.json').read_text())
 assert r['status']=='PASS'
 for i,h in enumerate(r['projection_hashes']):
  f=Path('/tmp/zsig300')/f'{i:04}.npy';dest=f.with_suffix('.npy.xzst')
  data=get(f);assert sha(data)==h
  if sys.argv[1]=='restore':
   if not f.exists():f.write_bytes(data)
  elif sys.argv[1]=='compact' and f.exists():
   if not dest.exists():
    with dest.open('xb') as z:z.write(pack(data))
   assert unpack(dest.read_bytes())==data==f.read_bytes()
   f.unlink()
