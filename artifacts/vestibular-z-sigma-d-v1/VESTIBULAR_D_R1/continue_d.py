"""Manual admission only. Pending archive entries keep their original names."""
from recovery import *
import shutil,fcntl
STATE=ROOT/'FREEZE_R1.json'
BASE_HASH='a2a69eac2f960815c4cc6197dc7a462d660f95e2f6520606f0bf326a9abecfc6'
CASES=[('02_minus_xy','minus_xy',3.75),('03_TplusZ','TplusZ',2.4)]
def identity():
    base.verify(BASE_HASH) if base.freeze==OLD/'FREEZE.json' else None
    original=read(OLD/'FREEZE.json')
    assert sha(OLD/'FREEZE.json')==BASE_HASH
    for p in (OLD/'FREEZE.json',OLD/'01_xy/native/VERIFIED.json',OLD/'02_minus_xy/native/EXIT.json',OLD/'ABORT.jsonl',ROOT/'salvage/RECEIPT.json',*ROOT.glob('*.py')):
        original[str(p.relative_to(base.W))]=sha(p)
    return original
def preflight():
    base.check_base()
    assert read(OLD/'01_xy/native/VERIFIED.json')['raw']['header_count_consistent']
    assert read(OLD/'02_minus_xy/native/EXIT.json')['code']==-15
    assert read(OLD/'02_minus_xy/STARTS.jsonl')['total']==298
    assert read(ROOT/'salvage/RECEIPT.json')['verified']
    assert identity()==read(STATE)
    base.freeze=STATE
    base.verify(sha(STATE))
class Routed(Link):
    def put(self,name,data):
        if self.path.name=='02_minus_xy_R1':
            # 0..285 belong to the aborted run. Two free slots store new admission and transport records.
            if name.startswith('block-'):
                idx=int(name[6:12])
                assert 0<=idx<1248
                name=f'block-{idx+286:06}.bin'
            elif name=='transport.bin':name='block-001534.bin'
            elif name=='admission.json':name='block-001535.bin'
        return super().put(name,data)
def coverage(signed,folder):
    vc.CANDIDATE=cos.PREFIX=PREFIX+folder+'/'
    objs=vc.read_objects(signed)
    expected=(base.K/(folder+'.txt')).read_text().splitlines()
    assert len(set(expected))==1555 and set(expected)<=set(objs)
    expires=float('inf')
    for key in expected:
        g,a=vc.VerifiedCOS.validate_link(objs,key,'GET')
        u,b=vc.VerifiedCOS.validate_link(objs,key,'PUT')
        assert g!=u
        expires=min(expires,a,b)
    assert expires-time.time()>36000
    r1=folder=='02_minus_xy'
    return dict(expires=expires,keys=len(expected),signed_sha=sha(signed),blocks=1248 if r1 else 1536,
                block_offset=286 if r1 else 0,metadata='meta-* and INDEX.json',
                transport='block-001534.bin' if r1 else 'transport.bin',admission='block-001535.bin' if r1 else 'admission.json')
def run(signed,count):
    with (base.O/'JOINT_SERIES.lock').open('a') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        seal=sha(STATE)
        preflight()
        for i,(folder,case,end) in enumerate(CASES[:count]):
            base.ledger(2+i)
            base.verify(seal)
            p=OLD/(folder+'_R1')
            j=p/'native'
            info=coverage(signed,folder)
            p.mkdir(mode=0o700)
            j.mkdir()
            w=Watch(j)
            cos.capacity=info['blocks']
            cos.client=Routed(p,signed,w)
            for name in ('PROBE','STARTS','transport'):(p/(name+'.jsonl')).touch()
            save(p/'COVERAGE.json',info)
            save(p/'ADMISSION.json',dict(case=case,attempt=2-i,ordinal=299+i,end=end,base=BASE_HASH,freeze=seal,resources=base.admit(p),cycles_s=WAIT,columns=628,threads=1))
            for src in [base.C/'Z_SIGMA.inc',base.C/base.old.LIB,base.C/(case+'.pwl.inc'),base.C/'Z_SIGMA_observations.csv',base.C/'D_REQUEST.md',base.osdi,base.model,OLD/(case+'.cir'),OLD/'FREEZE.json',STATE,*OLD.glob('*.py'),*ROOT.glob('*.py')]:
                dst=j/('BENCH.cir' if src.suffix=='.cir' else src.name)
                shutil.copyfile(src,dst)
                assert sha(dst)==sha(src)
            if i==0:assert sha(j/'BENCH.cir')==sha(OLD/'02_minus_xy/native/BENCH.cir')
            (j/'approved.cmd').write_text('*ng_script\nlet op_verified = 0\n')
            try:
                journal(p/'PROBE.jsonl',**cos.put('transport.bin',os.urandom(cos.LIMIT)))
                journal(p/'PROBE.jsonl',**cos.put('admission.json',STATE.read_bytes()))
                base.launch(j,w,lock,case,end,2+i,seal)
                assert read(j/'VERIFIED.json')['freeze']==seal
            except BaseException as exc:
                journal(ROOT/'ABORT.jsonl',case=case,error=type(exc).__name__)
                raise
        save(ROOT/'FINISHED.json',dict(total=298+count,freeze=seal))
if __name__=='__main__':
    if sys.argv[1]=='prepare':
        assert not STATE.exists()
        save(STATE,identity())
        preflight()
        base.ledger(2)
        for folder,case,end in CASES:print(case,coverage(Path(sys.argv[2]),folder))
        print(sha(STATE),old.resources(ROOT))
    elif sys.argv[1] in ('minus-once','both-once') and len(sys.argv)==4:
        assert sha(STATE)==sys.argv[3]
        run(Path(sys.argv[2]),1 if sys.argv[1]=='minus-once' else 2)
