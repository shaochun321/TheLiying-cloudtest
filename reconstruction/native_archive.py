"""Read-only native RAW and archive193 decoding, checked against frozen identities."""
from pathlib import Path
import hashlib
import json
import re

import numpy as np
import zstandard as zstd

from .verify import require


def read_header(path, *, op=False):
    with path.open("rb") as stream:
        data = stream.read(2_000_000)
    head, sep, _ = data.partition(b"Binary:\n")
    require(bool(sep), "Incomplete RAW header")
    text = head.decode("latin1")
    fields = [line.split() for line in text.split("Variables:\n", 1)[1].splitlines()]
    names = [entry[1].lower() for entry in fields if len(entry) >= 3 and entry[0].isdigit()]
    count = int(re.search(r"No. Points:\s*(\d+)", text)[1])
    width = int(re.search(r"No. Variables:\s*(\d+)", text)[1])
    require(len(names) == width and "complex" not in text, "Invalid native columns")
    require(op or len(set(names)) == width, "Duplicate RAW column")
    return head + sep, names, count


def load_raw(path, *, op=False):
    header, names, count = read_header(path, op=op)
    require(count == 1 if op else count > 1, "Invalid point count")
    require(path.stat().st_size == len(header)+count*len(names)*8, "Partial RAW records")
    matrix = np.memmap(path, dtype="<f8", mode="r", offset=len(header), shape=(count, len(names)))
    vectors = {}
    for name, column in zip(names, matrix.T, strict=True):
        if name in vectors:
            require(vectors[name].tobytes() == column.tobytes(), "Conflicting OP copies")
        vectors[name] = column
    return vectors


def decode_col(frame, n):
    decoded = zstd.ZstdDecompressor().decompress(frame, max_output_size=n*8)
    words = np.frombuffer(decoded, dtype="u1").reshape(8, n).T.copy().view("<u8").reshape(n)
    return np.bitwise_xor.accumulate(words).view("<f8")


def restore(archive, pack):
    identity = json.loads((archive / "RAW_IDENTITY.json").read_bytes())
    header, names, count = read_header(archive / "FINAL_HEADER.bin")
    require(count == identity["complete_records"] and count > 1, "Count mismatch")
    require(pack.stat().st_size == identity["archive_pack_bytes"], "Missing pack bytes")
    require(not (archive / "TRAILING_BYTES.bin").stat().st_size, "Residual fragment")
    require(len(header)+count*len(names)*8 == identity["original_raw_bytes"], "RAW size mismatch")
    data = np.empty((len(names), count), dtype="<f8")
    sha = hashlib.sha256(header)
    payload = hashlib.sha256()
    start = 0
    with pack.open("rb") as stream:
        for line in (archive / "BLOCKS.jsonl").read_text().splitlines():
            rec = json.loads(line)
            n = rec["rows"]
            require(rec["first_row"] == start and len(rec["columns"]) == len(names), "Block order")
            for column, (offset, size) in enumerate(rec["columns"]):
                stream.seek(offset)
                data[column, start:start+n] = decode_col(stream.read(size), n)
            block = data[:, start:start+n].T.tobytes()
            require(hashlib.sha256(block).hexdigest() == rec["raw_payload_sha256"], "Block hash")
            sha.update(block)
            payload.update(block)
            start += n
    require(start == count and payload.hexdigest() == identity["row_order_payload_sha256"], "Rows")
    require(sha.hexdigest() == identity["reconstructed_raw_sha256"], "Native RAW SHA256")
    data.flags.writeable = False
    return dict(zip(names, data, strict=True))
