"""Use only on a fresh, private runtime file. Read canonical data from the pack."""
from pathlib import Path
import hashlib, json, os, tempfile, subprocess, sys
import numpy as np
from tools import archive193 as codec
from reconstruction.verify import require

class Pack:
    def __init__(self, path):
        self.path = path
        self.stream = None

    def prepare_block(self, size):
        if self.stream is None:
            self.stream = self.path.open('x+b')

    def __getattr__(self, name):
        return getattr(self.stream, name)

    def open_reader(self):
        return self.path.open('rb')

    def size(self):
        return self.path.stat().st_size

def start(raw, root):
    require(__debug__ and not root.exists(), 'requires assertions and new archive')
    return codec.Archiver(raw, root, Pack(root/'native-columns.zstpack'))

def blocks(root, partial=False):
    """Stream exact canonical bytes; partial mode yields committed payload only."""
    if not partial:
        meta=json.loads((root/'RAW_IDENTITY.json').read_text())
        require(meta['header_count_consistent'], 'incomplete')
        header=(root/'FINAL_HEADER.bin').read_bytes()
        total=hashlib.sha256(header)
        yield header
    count=0
    with (root/'native-columns.zstpack').open('rb') as pack, (root/'BLOCKS.jsonl').open() as journal:
        for line in journal:
            if partial and not line.endswith('\n'):
                break
            rec=json.loads(line)
            require(count==rec['first_row'], 'sequence')
            a=np.empty((rec['rows'],len(rec['columns'])),dtype='<f8')
            for j,(offset,size) in enumerate(rec['columns']):
                pack.seek(offset)
                a[:,j]=codec.decode_col(pack.read(size),len(a))
            payload=a.tobytes()
            require(codec.digest(payload)==rec['raw_payload_sha256'],'block integrity')
            if not partial:
                total.update(payload)
            count+=len(a)
            yield payload
    if not partial:
        require(count==meta['declared_points'] and total.hexdigest()==meta['reconstructed_raw_sha256'],'identity')

def mock_header(n):
    names=['time']+[f'v(dummy{i})' for i in range(805)]
    return (f'Title: synthetic\nFlags: real\nNo. Variables: 806\nNo. Points: {n:12d}\nVariables:\n'+
            ''.join(f'{i} {k} voltage\n' for i,k in enumerate(names))+'Binary:\n').encode()

def mock_chunk(first,n):
    a=np.zeros((n,806),dtype='<f8')
    a[:,0]=np.arange(first,first+n)*1e-6
    a[:,1:10]=np.sin(a[:,0,None]*np.arange(1,10))
    a[:,10:]=np.arange(796)
    return a.tobytes()

def interrupted(base):
    raw=base/'mock.raw'
    raw.write_bytes(mock_header(0)+mock_chunk(0,4096))
    arch=start(raw,base/'partial')
    arch.poll()
    os._exit(73)

def test(out):
    with tempfile.TemporaryDirectory(dir='/tmp') as tmp, tempfile.TemporaryDirectory(dir=out) as work:
        base=Path(tmp)
        proc=subprocess.run([sys.executable,'-m','tools.joint_archive','interrupt',tmp])
        require(proc.returncode==73,'injected abort')
        partial=base/'partial'
        require(b''.join(blocks(partial,True))==mock_chunk(0,2048) and not (partial/'RAW_IDENTITY.json').exists(),'abort recovery')
        raw=base/'pressure.raw'
        root=Path(work)/'pack'
        n=1000000
        expected=hashlib.sha256(mock_header(n))
        peak=0
        raw.write_bytes(mock_header(0))
        arch=start(raw,root)
        with raw.open('ab',buffering=0) as f:
            for i in range(0,n,4096):
                b=mock_chunk(i,min(4096,n-i))
                expected.update(b)
                f.write(b)
                arch.poll()
                peak=max(peak,raw.stat().st_blocks*512)
        with raw.open('r+b') as f:
            f.write(mock_header(n))
        ident=arch.finish()
        require(ident['header_count_consistent'] and peak<raw.stat().st_size and
                expected.hexdigest()==ident['reconstructed_raw_sha256'],'pressure')
        raw.unlink()
        check=hashlib.sha256()
        for block in blocks(root):
            check.update(block)
        require(check.digest()==expected.digest(),'stream retrieval')
        v=codec.ArchiveVectors(root,cache_bytes=16<<20)
        require(np.array_equal(v['time'],np.arange(n)*1e-6) and np.all(v['v(dummy804)']==795),'vectors')
        codec.save(out/'MOCK.json',dict(synthetic=True,constant_columns=796,abort_committed_rows=2048,
            peak_allocated_after_poll=peak,verified_stream=check.hexdigest(),identity=ident))

if __name__=='__main__':
    if sys.argv[1]=='interrupt':
        interrupted(Path(sys.argv[2]))
    else:
        test(Path(sys.argv[1]))
