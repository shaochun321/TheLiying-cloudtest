"""One-way thermal F2 serial dispatcher. No solver retries. No reads of the signing URLs here."""
from pathlib import Path
import argparse,fcntl,hashlib,json,os,subprocess,sys,time

CODE=Path(__file__).resolve().parent
from plan import FIRST, CASES, EXPERIMENT
STAGE=CODE.parents[3]/'output/F2_WARM_LOCAL_R1_STAGE'
def check(x,label):
    if not x: raise RuntimeError(label)
def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def get(p):return json.loads(p.read_bytes())
def mark(kind,case,**fields):
    with (STAGE/'SERIES.jsonl').open('a') as f:
        f.write(json.dumps(dict(t=time.time(),state=kind,case=case,**fields))+'\n')
        f.flush();os.fsync(f.fileno())
def reviewed(case,freeze):
    folder=STAGE/case
    v=get(folder/'VERIFIED.json')
    m=get(folder/'META_VERIFIED.json')
    starts=get(folder/'STARTS.jsonl')
    root=folder/'native'
    i=CASES.index(case)
    check(v['ordinal']==starts['total']==FIRST+i and v['experiment']==starts['run']==EXPERIMENT and
          freeze==v['freeze']==starts['freeze']==sha(root/'FREEZE.json'),'predecessor ID')
    check((folder/'STORAGE.json').exists() and not (folder/'REVIEW.jsonl').exists() and
          v['raw']['final_archive_roundtrip_verified'] and v['raw']['accepted_order_time_verified'] and
          v['index']==m['index']==get(folder/'ORDER_RECEIPT.json')['index'] and v['index']['verified'] and
          get(root/'archive/EXIT.json')['code']==0 and not get(root/'DIAGNOSTICS.json')['fatal'],'predecessor archive')
    for f,k in [('PAIR','pair_sha'),('SCORE','score_sha')]:
        name='scores/'+f+'.json'
        check(sha(root/name)==m['members'][name]==v[k],'score identity')
    check(v['cache_sha']==m['members']['archive/CACHE.json']==sha(root/'archive/CACHE.json'),'replay proof')
    pair=get(root/'scores/PAIR.json')
    check(pair['case']==case and pair['data_ok'],'score incomplete or POR')
    return pair

def dispatch():
    ap=argparse.ArgumentParser()
    ap.add_argument('freeze')
    ap.add_argument('signed',type=Path)
    ap.add_argument('--approved-ordinals',nargs='+',type=int,required=True)
    opt=ap.parse_args()
    check(opt.approved_ordinals==[333] and FIRST==333 and CASES==('03_local',),'unapproved scope')
    os.umask(0o077)
    with (STAGE/'SERIES.lock').open('a') as f:
        fcntl.flock(f,fcntl.LOCK_EX|fcntl.LOCK_NB)
        check(not (STAGE/'SERIES.jsonl').exists(),'queue already enrolled')
        check(sha(STAGE/'FREEZE.json')==opt.freeze,'invalid freeze')
        check(not any((STAGE/c).exists() for c in CASES),'case already occupied')
        check(opt.signed.is_file(),'missing signed input')
        mark('SERIAL_ARMED',None,ordinals=opt.approved_ordinals,freeze=opt.freeze,pid=os.getpid())
        for ordinal in opt.approved_ordinals:
            case=CASES[ordinal-FIRST]
            try:
                for p in CASES[:ordinal-FIRST]:
                    reviewed(p,opt.freeze)
                check(sha(STAGE/'FREEZE.json')==opt.freeze,'freeze drift')
                check(not (STAGE/'HOLD_NEXT').exists(),'manual inter-case hold')
                mark('ADMISSION',case,ordinal=ordinal)
                cmd=[sys.executable,'-B',str(CODE/'production.py'),'start',case,opt.freeze,
                     str(opt.signed.resolve()),'--approved-ordinal',str(ordinal)]
                with (STAGE/(case+'_supervisor.log')).open('xb') as log:
                    p=subprocess.Popen(cmd,env=dict(os.environ,F2_CASE=case,OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1'),
                                       stdout=log,stderr=subprocess.STDOUT,stdin=subprocess.DEVNULL)
                    mark('SUPERVISOR',case,pid=p.pid)
                    check(p.wait()==0,'supervisor halted')
                pair=reviewed(case,opt.freeze)
                mark('ARCHIVED_AND_SCORED',case,spatial_pair=pair['directional_pair'],overlap=pair['overlap'])
            except BaseException as e:
                mark('REVIEW_NO_RETRY',case,reason=type(e).__name__)
                raise
        mark('QUEUE_COMPLETE',None)
if __name__=='__main__':dispatch()
