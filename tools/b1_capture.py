"""Append-only archive193 format. Never punch or edit the native source."""
from pathlib import Path
import hashlib
import json
import os
import struct
import shutil

import numpy as np
import zstandard as zstd

from reconstruction.b1_audit import PLAN
from reconstruction.native_archive import decode_col, read_header
from reconstruction.verify import require
from tools import archive193


def sha(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()


def save(path, data):
    tmp = path.with_suffix(path.suffix + '.new')
    tmp.write_text(json.dumps(data, ensure_ascii=False, indent=2, allow_nan=False) + '\n')
    tmp.replace(path)


def read(path):
    return json.loads(path.read_bytes())


def progress(raw):
    if not raw.is_file():
        return 0, 0.
    with raw.open('rb') as f:
        h, sep, _ = f.read(65536).partition(b'Binary:\n')
        if not sep:
            return 0, 0.
        width = int(h.split(b'No. Variables:')[1].split()[0])
        base = len(h)+len(sep)
        n = (os.fstat(f.fileno()).st_size-base)//(width*8)
        if n <= 0:
            return 0, 0.
        f.seek(base+(n-1)*width*8)
        return n, struct.unpack('<d', f.read(8))[0]


def validate(folder, destination=None):
    """Reconstruct header, every original native row and any fragment in order."""
    header = (folder/'FINAL_HEADER.bin').read_bytes()
    full = hashlib.sha256(header)
    payload = hashlib.sha256()
    fmt = read(folder/'FORMAT.json')
    width = fmt['variables']
    if destination:
        destination.write(header)
    rows = 0
    last = None
    with (folder/'native-columns.zstpack').open('rb') as pack:
        for line in (folder/'BLOCKS.jsonl').read_text().splitlines():
            rec = json.loads(line)
            n = rec['rows']
            require(rec['first_row'] == rows and len(rec['columns']) == width, 'Archive index')
            data = np.empty((n,width), dtype='<f8')
            for j,(offset,size) in enumerate(rec['columns']):
                require(pack.tell() == offset, 'Wrong frame offset')
                data[:,j] = decode_col(pack.read(size),n)
            block = data.tobytes()
            require(hashlib.sha256(block).hexdigest() == rec['raw_payload_sha256'], 'Row SHA')
            full.update(block)
            payload.update(block)
            if destination:
                destination.write(block)
            rows += n
            last = float(data[-1,0])
        require(not pack.read(1), 'Unindexed frame')
    tail = (folder/'TRAILING_BYTES.bin').read_bytes()
    full.update(tail)
    if destination:
        destination.write(tail)
    return dict(complete_records=rows, last_time_s=last, variables=width, trailing_bytes=len(tail),
                reconstructed_raw_sha256=full.hexdigest(), row_order_payload_sha256=payload.hexdigest())


class Capture:
    chunk = 4096

    def __init__(self, raw, folder, floor):
        require(sha(Path(archive193.__file__)) == PLAN['codec_sha256'], 'Archive codec identity')
        self.raw, self.folder, self.floor = raw,folder,floor
        header, names, _ = read_header(raw)
        self.width = len(names)
        self.base = len(header)
        self.done = 0
        self.compressor = zstd.ZstdCompressor(level=3)
        folder.mkdir()
        (folder/'INITIAL_HEADER.bin').write_bytes(header)
        save(folder/'FORMAT.json',dict(version=1,codec='archive193 per-column XOR, byte planes, zstd',
             variables=self.width,names=names,payload_offset=self.base,block_rows=self.chunk,
             no_time_shift=True,no_interpolation=True,no_decimation=True,source_runtime=str(raw),
             runtime_is_sparse_NOT_original_RAW=False))
        self.pack = folder/'native-columns.zstpack'
        self.index = folder/'BLOCKS.jsonl'
        self.pack.touch(exist_ok=False)
        self.index.touch(exist_ok=False)

    def sync(self, final=False):
        stride = self.width*8
        ready = (self.raw.stat().st_size-self.base)//stride
        if not final:
            ready -= 2*self.chunk
        if ready-self.done < (1 if final else self.chunk):
            return
        with self.raw.open('rb') as inp, self.pack.open('r+b') as out, self.index.open('a') as idx:
            inp.seek(self.base+self.done*stride)
            out.seek(0,2)
            while ready-self.done >= (1 if final else self.chunk):
                n = min(self.chunk, ready-self.done)
                block = inp.read(n*stride)
                require(len(block) == n*stride, 'Short native block')
                frames = [self.compressor.compress(c.tobytes()) for c in archive193.encode(block,self.width)]
                if shutil.disk_usage(self.folder).free < self.floor + sum(map(len,frames)) + (2<<20):
                    raise OSError('Workspace reserve before next block')
                offsets = []
                for frame in frames:
                    offsets.append((out.tell(),len(frame)))
                    out.write(frame)
                out.flush()
                os.fsync(out.fileno())
                out.seek(offsets[0][0])
                decoded = np.column_stack([decode_col(out.read(size),n) for _,size in offsets])
                require(decoded.tobytes()==block, 'Frame roundtrip')
                digest = hashlib.sha256(block).hexdigest()
                idx.write(json.dumps(dict(first_row=self.done,rows=n,columns=offsets,
                        raw_payload_sha256=digest,roundtrip_sha256=digest),separators=(',',':'))+'\n')
                idx.flush()
                os.fsync(idx.fileno())
                self.done += n

    def finish(self):
        self.sync(final=True)
        header,names,count = read_header(self.raw)
        require(len(header)==self.base and names==read(self.folder/'FORMAT.json')['names'],'Header drift')
        (self.folder/'FINAL_HEADER.bin').write_bytes(header)
        with self.raw.open('rb') as f:
            f.seek(self.base+self.done*self.width*8)
            (self.folder/'TRAILING_BYTES.bin').write_bytes(f.read())
        result = validate(self.folder)
        digest = sha(self.raw)
        require(digest == result['reconstructed_raw_sha256'] and self.done==result['complete_records'],
                'Full native identity mismatch')
        result.update(status='NATIVE_RAW_BYTES_LOSSLESSLY_ARCHIVED',sha256=digest,
                      declared_points=count,header_count_consistent=count==self.done and not result['trailing_bytes'],
                      original_raw_bytes=self.raw.stat().st_size,archive_pack_bytes=self.pack.stat().st_size,
                      pack_sha256=sha(self.pack),interpolation=False,time_shift=False,
                      final_archive_roundtrip_verified=True)
        save(self.folder/'RAW_IDENTITY.json',result)
        return result
