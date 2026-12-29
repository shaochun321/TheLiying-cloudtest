"""Original telemetry/log patterns, unpacker and strict JSON helpers.
Sources in output/ZX_NEXT/resume.py and ZX_303_KIT/{archive_cos,verified_cos}.py.
Isolated from legacy launch and mutable transport globals.
"""
import json, os, re, shutil, struct, urllib.request
from pathlib import Path
HOST = 'thermal-g3-results-1516996281.cos.ap-guangzhou.myqcloud.com'
class TransportStop(RuntimeError):
    pass


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


def unique_keys(items):
    result = {}
    for key, value in items:
        if key in result:
            raise TransportStop('duplicate field')
        result[key] = value
    return result


def read_objects(path):
    return json.loads(path.read_bytes(), object_pairs_hook=unique_keys)['objects']


def unpack(data,rec):
    n=struct.unpack('<I',data[:4])[0]
    if json.loads(data[4:4+n])!=rec:
        raise ValueError('block index')
    return data[4+n:]

def resources(p):
    cg=Path('/sys/fs/cgroup')
    def num(name):
        q=cg/name
        s=q.read_text().strip() if q.exists() else ''
        return int(s) if s.isdigit() else None
    available=int(re.search(r'MemAvailable:\s*(\d+)',Path('/proc/meminfo').read_text())[1])*1024
    m,used=num('memory.max'),num('memory.current')
    if m and used is not None:
        stat=cg/'memory.stat'
        stats=dict(line.split() for line in stat.read_text().splitlines()) if stat.exists() else {}
        available=min(available,m-used+int(stats.get('inactive_file',0)))
    return dict(free=shutil.disk_usage(p).free,tmp=shutil.disk_usage('/tmp').free,
                ram=available,cgroup_max=m,current=used,peak=num('memory.peak'))

def logs(text):
    result={'fatal':[],'review':[],'startup':[]}
    for l in text.splitlines():
        if re.search(r'(?i)unrecognized variable|no such vector|unknown parameter|unsupported data type|simulation (aborted|interrupted)|timestep too small|segmentation fault|doAnalyses:|write error|no space left|^\s*(error|panic|fatal|traceback)|not available or has zero length',l):
            result['fatal'].append(l)
        elif 'initialization file spinit' in l or 'stepping completed' in l:
            result['startup'].append(l)
        elif re.search(r'(?i)warning|singular matrix|failed to converge|failed|not found',l):
            result['review'].append(l)
    return result
