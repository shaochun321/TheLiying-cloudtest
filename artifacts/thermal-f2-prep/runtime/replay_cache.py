"""One case, one anonymous tmpfs file. Only acknowledged COS response bodies enter."""
import os
import tempfile
import threading
from collections import Counter
from inherited import resources

MiB=1<<20
CAP=3072*MiB
# Reclaim replicas before the existing 640 MiB tmp / 2048 MiB RAM hold.
TMP_FLOOR=1024*MiB
RAM_FLOOR=2816*MiB
PAGE=os.sysconf('SC_PAGE_SIZE')

class VerifiedReplay:
    def __init__(self,binding,limit=CAP):
        if not 0<=limit<=CAP:
            raise ValueError('cache capacity')
        self.binding=dict(binding)
        self.lock=threading.Lock()
        self.limit=limit
        self.entries={}
        self.size=self.peak=self.physical_peak=0
        self.ack=0
        self.bytes=Counter()
        self.count=Counter()
        self.hits={'rebuild':[],'score':[]}
        self.fp=tempfile.TemporaryFile(dir='/tmp',prefix='f2-verified-',buffering=0)
        self.enabled=bool(limit)
    def note(self,what,n):
        self.count[what]+=1
        self.bytes[what]+=n
    def _trim(self,m):
        room=min(m['tmp']-TMP_FLOOR,m['ram']-RAM_FLOOR)
        if room<0 and self.size:
            goal=max(0,self.size+room-64*MiB)
            while self.size>goal:
                _,(offset,_,n,_)=self.entries.popitem()
                self.size=offset
                self.note('evict',n)
            self.fp.truncate(self.size)
        return room
    def pressure(self):
        with self.lock:
            self._trim(resources('/tmp'))
    def remember(self,i,key,expected,b):
        # Called only by the ordered sender, after COS equality & durable receipt.
        with self.lock:
            if i!=self.ack or key!=self.binding['prefix']+f'block-{i:06}.bin' or len(b)!=expected['bytes']:
                raise ValueError('unbound acknowledgement')
            self.ack+=1
            self.note('first_verified',len(b))
            extent=((len(b)+PAGE-1)//PAGE)*PAGE
            if (not self.enabled or self.size+extent>self.limit or
                    self._trim(resources('/tmp'))<extent+32*MiB):
                self.note('bypass',len(b))
                return
            try:
                if os.pwrite(self.fp.fileno(),b,self.size)!=len(b):
                    raise OSError('short replica')
                used=os.fstat(self.fp.fileno()).st_blocks*512
                if used>self.limit:
                    raise OSError('replica allocation')
            except OSError:
                self.fp.truncate(self.size)
                self.enabled=False
                self.note('write_skipped',len(b))
                return
            self.entries[i]=(self.size,key,len(b),expected['sha256'])
            self.size+=extent
            self.peak=max(self.peak,self.size)
            self.physical_peak=max(self.physical_peak,used)
            self.note('admitted',len(b))
    def fetch(self,link,i,key,expected,first_pass,meta):
        # Both consuming passes remain in native block order. The sender is drained.
        phase='rebuild' if first_pass else 'score'
        if self.binding!=link.binding or key!=link.keys[i] or i!=self.count[phase]:
            raise ValueError('case or replay order changed')
        self.pressure()
        hit=self.entries.get(i)
        if hit is None:
            b=link.fetch(i,key,expected)
            src='cos'
        else:
            offset,k,n,h=hit
            if (k,n,h)!=(key,expected['bytes'],expected['sha256']):
                raise ValueError('replica identity drift')
            b=os.pread(self.fp.fileno(),n,offset)
            src='local'
        if meta(b)!=expected:
            raise ValueError('replay byte identity failed')
        if hit is not None:
            self.hits[phase].append(i)
        self.note(phase,len(b))
        self.note(phase+'_'+src,len(b))
        return b
    def report(self,records):
        n=len(records)
        total=sum(r['object']['bytes'] for r in records)
        for k in ('first_verified','rebuild','score'):
            if self.count[k]!=n or self.bytes[k]!=total:
                raise ValueError('incomplete replay')
        saved=sum(self.bytes[k+'_local'] for k in self.hits)
        down=total+sum(self.bytes[k+'_cos'] for k in self.hits)
        if saved+down!=3*total or max(self.peak,self.physical_peak)>self.limit:
            raise ValueError('cache accounting mismatch')
        return dict(binding=self.binding,cap_bytes=self.limit,peak_bytes=self.peak,
            peak_allocated_bytes=self.physical_peak,counts=dict(self.count),bytes=dict(self.bytes),
            successful_raw_get_bytes=down,three_get_reference_bytes=3*total,saved_bytes=saved,
            local_slots=self.hits,all_blocks_verified_on_COS=True,
            full_fresh_remote_rebuild=not self.hits['rebuild'],
            full_fresh_remote_score=not self.hits['score'])
    def close(self):
        with self.lock:
            self.fp.close()
            self.entries.clear()
            self.size=0
