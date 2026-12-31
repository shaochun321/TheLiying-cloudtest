"""Read-only admission of an incrementally written real ngspice binary header."""
from pathlib import Path
from tools.archive193 import header

def ready(raw,expected_columns,finished=False):
    """Return None while incomplete; pass the exact header to the existing parser."""
    limit=2_000_000
    with Path(raw).open('rb') as f:
        while f.tell()<limit:
            line=f.readline(limit-f.tell())
            if line==b'Binary:\n':
                end=f.tell()
                break
            if not line.endswith(b'\n'):
                if finished or f.tell()>=limit:
                    raise ValueError('truncated or oversized RAW header')
                return None
        else:
            raise ValueError('no binary marker inside archive193 header limit')
    h,nv,n,names=header(raw)
    if len(h)!=end or nv!=expected_columns or len(set(names))!=nv or names[0]!='time':
        raise ValueError('header identity mismatch')
    if finished and (n<=0 or raw.stat().st_size!=end+8*nv*n):
        raise ValueError('final RAW length/count mismatch')
    return h,nv,n,names
