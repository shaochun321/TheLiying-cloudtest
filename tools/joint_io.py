"""Non-launching queue and full-disk archive checks. Never removes originals."""
from pathlib import Path
import json, hashlib, shutil, os, re, time
import zstandard as zstd
from tools import archive193 as codec
from reconstruction.verify import require

QUEUE=list(enumerate(('Rp','Tp','RplusZ','TplusZ'),300))
PLAN=806*8*1000000

def measure(work):
    cg=Path('/sys/fs/cgroup')
    m=int((cg/'memory.max').read_text())
    used=int((cg/'memory.current').read_text())
    disks={str(p):shutil.disk_usage(p)._asdict() for p in (work,Path('/tmp'))}
    return dict(timestamp=time.time(),bytes_per_row=6448,planning_bytes=PLAN,disks=disks,
        memory_max=m,memory_current=used,memory_headroom=m-used,
        full_disk_and_pack_planning_space=disks[str(work)]['free']>=2*PLAN+2**30,
        serial_queue=QUEUE,authorized=False,additional_starts=0)

def checksum(path):
    h=hashlib.sha256()
    with path.open('rb') as f:
        for b in iter(lambda:f.read(1<<20),b''):
            h.update(b)
    return h.hexdigest()

def compress_complete(raw,dest):
    """Only for a closed full RAW, never an Archiver runtime file."""
    h,nv,n,names=codec.header(raw)
    size=raw.stat().st_size
    with raw.open('rb') as src:
        hole=os.lseek(src.fileno(),0,os.SEEK_HOLE)
    require(n>0 and size==len(h)+n*nv*8 and hole==size,'partial or sparse')
    sha=checksum(raw)
    with raw.open('rb') as src,dest.open('xb') as f:
        zstd.ZstdCompressor(level=3).copy_stream(src,f)
        f.flush()
        os.fsync(f.fileno())
    check=hashlib.sha256()
    with zstd.open(dest,'rb') as f:
        for b in iter(lambda:f.read(1<<20),b''):
            check.update(b)
    require(check.hexdigest()==sha,'retrieval failed')
    return dict(raw_sha256=sha,compressed_sha256=checksum(dest),bytes=size,points=n)

def sample(old):
    with zstd.open(old,'rb') as f:
        b=f.read(1<<20)
        head,payload=b.split(b'Binary:\n',1)
        nv=int(re.search(rb'No. Variables:\s*(\d+)',head)[1])
        payload+=f.read(8192*nv*8-len(payload))
    comp=zstd.ZstdCompressor(level=3)
    total=sum(len(comp.compress(c.tobytes())) for i in range(8)
        for c in codec.encode(payload[i*8192*nv:(i+1)*8192*nv],nv))
    return dict(source='RUN297 first 8192 rows only',width=nv,ratio=total/len(payload),
        illustrative_pack_bytes=round(PLAN*total/len(payload)),capacity_guarantee=False)

def retrieve(pack,output):
    """Stream verified archive to a new file on a sufficiently large external disk."""
    from tools.joint_archive import blocks
    temp=output.with_name(output.name+'.partial')
    with temp.open('xb') as f:
        for b in blocks(pack):
            f.write(b)
        f.flush()
        os.fsync(f.fileno())
    meta=json.loads((pack/'RAW_IDENTITY.json').read_text())
    require(checksum(temp)==meta['reconstructed_raw_sha256'],'disk verification')
    os.link(temp,output)
    temp.unlink()

if __name__=='__main__':
    import sys
    if len(sys.argv)!=3:raise SystemExit('python -m tools.joint_io PACK_DIR NEW_RAW')
    retrieve(Path(sys.argv[1]),Path(sys.argv[2]))
