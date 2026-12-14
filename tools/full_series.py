"""One serial queue, signed by the local frozen input digests. No retry path."""
import os,sys,shutil,tempfile,traceback,platform
from pathlib import Path
from tools.b1_series import ROOT,sha,read,save,BIN,PLAN,TICKS,snapshot,state,supervise,now,capacity
from tools import archive193
from reconstruction.verify import require
from reconstruction.b1_full import score,export_full
from reconstruction.b1_guard import ARCHIVE_MARGIN

def resources():
    status=capacity(ROOT)
    return {k:status[k] for k in ('workspace_free','scratch_free','scratch_fs','workspace_fs','shared_filesystem','memory_headroom','memory_limit')}

def preflight():
    parent=read(ROOT/'upstream/STATE.json')
    require(parent['stage']=='NATIVE_COMPLETE' and parent['starts']==[272,273] and parent['native_total']==269,'Prior launches')
    require(sha(BIN)==PLAN['backend_sha256'] and sha(Path(archive193.__file__))==PLAN['codec_sha256'],'Binary identities')
    queue=export_full(ROOT/'build')
    save(ROOT/'PREFLIGHT.json',dict(queue=queue,prior_native=parent['native_total'],frozen=snapshot(),
      resources=resources(),backend_sha256=sha(BIN),checkpoint_minutes=TICKS,world_integrations=0,
      python=sys.version,platform=platform.platform(),wall_cap=None,raw_cap=None,retry=False,
      scope='Two otolith sites, four G0 groups and shared load with B and recb. No gyro/Theta.'))

def decision(case,result):
    if not all(result['extra'].values()) or result['domain']['result']!='PASS':return 'STOP_HARDWARE'
    if result['common']['normalized_status']=='FAIL':return 'STOP_COMMON_KCL'
    if case=='quiet' and (result['function']!='PASS' or result['original_charge']!='PASS'):return 'STOP_QUIET'
    if any(k.endswith('common_charge') or k.endswith('physical_bridge') or k.endswith('signed_export_equation') for k in result['original']['failed']):return 'STOP_PHYSICAL'
    return 'FUNCTION_ONLY'

def trial(job):
    n=job['run']
    cfg=read(ROOT/'PREFLIGHT.json')
    require(snapshot()==cfg['frozen'] and sha(BIN)==PLAN['backend_sha256'],'Changed input')
    res=resources()
    require(min(res['scratch_free'],res['memory_headroom'])>ARCHIVE_MARGIN and res['workspace_free']>64<<20,'Resource unavailable')
    for p in Path('/proc').glob('[0-9]*/comm'):
        try:
            require(p.read_text().strip()!='ngspice' or p.with_name('stat').read_text().split(') ')[1].startswith('Z'),'Another solver active')
        except OSError:pass
    folder=ROOT/f'run-{n}'
    shutil.copytree(ROOT/'build'/folder.name,folder)
    save(folder/'CAPACITY.json',res)
    scratch=Path(tempfile.mkdtemp(prefix=f'full-{n}-',dir='/tmp'))
    save(folder/'RUNTIME.json',dict(scratch=str(scratch)))
    for k in job['runtime_inputs']:
        shutil.copyfile(folder/k,scratch/k)
        require(sha(scratch/k)==job['sha256'][k],'Stage mismatch')
    rec,ident=supervise(folder,scratch,n,job,reserve=0)
    require(rec['returncode']==0 and not rec['errors'] and not rec['stop'] and rec['klu'] and
        rec['counts']==dict(OP=1,TRAN=1,DC=0),'Incomplete native run')
    require(ident and ident['header_count_consistent'] and ident['final_archive_roundtrip_verified'],'Incomplete RAW')
    state('SCORING',run=n)
    require(snapshot()==cfg['frozen'] and all(sha(folder/k)==v for k,v in job['sha256'].items()),'Runtime identity')
    result=score(folder,scratch/'accepted.raw')
    save(folder/'SCORE.json',result)
    save(folder/'NUMERICAL_AUDIT.json',dict(gear=result['gear'],common=result['common'],actual_order='NOT_AVAILABLE'))
    save(folder/'TRANSIENT_ORIGIN_CHECK.json',result['startup'])
    disposition=decision(job['case'],result)
    summary=dict(run=n,case=job['case'],decision=disposition,rows=result['rows'],last_s=result['last_s'],
       columns=result['columns'],wall_s=rec['wall_s'],archive_bytes=ident['archive_pack_bytes'],
       function=result['function'],original_charge=result['original_charge'],failed=result['original']['failed'],
       extra_failed=[k for k,v in result['extra'].items() if not v],domain=result['domain']['result'],
       common_kcl=result['common']['normalized_status'],complete_energy='UNMEASURED',terminal_ledger='UNMEASURED')
    save(folder/'RESULT.json',summary)
    require(sha(scratch/'accepted.raw')==ident['sha256'] and sha(folder/'archive/native-columns.zstpack')==ident['pack_sha256'],'Final identity')
    if all(p.name=='accepted.raw' or ((folder/p.name).is_file() and sha(p)==sha(folder/p.name)) for p in scratch.iterdir()):
        shutil.rmtree(scratch)
        save(folder/'SCRATCH_RELEASE.json',dict(verified_duplicate_only=True,Beijing=now()))
    return summary

def execute():
    cfg=read(ROOT/'PREFLIGHT.json')
    require(cfg['queue']==read(ROOT/'build/INDEX.json') and not list(ROOT.glob('run-*')),'Queue')
    (ROOT/'STARTS.jsonl').touch(exist_ok=False)
    results=[]
    reason=None
    state('STARTING')
    try:
        for j in cfg['queue']:
            if (ROOT/'STOP_REQUEST').exists():
                reason='STOP_REQUEST'
                break
            result=trial(j)
            results.append(result)
            save(ROOT/'PROGRESS.json',results)
            print(now(),result,flush=True)
            if result['decision'].startswith('STOP'):
                reason=result['decision']
                break
    except Exception as error:
        reason=str(error) or type(error).__name__
        (ROOT/'EXCEPTION.log').write_text(traceback.format_exc())
    starts=sorted(read(p)['run'] for p in ROOT.glob('run-*/START.json'))
    save(ROOT/'FINAL_RESULT.json',dict(starts=starts,native_total=cfg['prior_native']+len(starts),results=results,
       stop_reason=reason,unstarted=[j['run'] for j in cfg['queue'] if j['run'] not in starts],Beijing=now()))
    state('HALTED' if reason else 'CLOSED',stop_reason=reason)
    if reason:raise SystemExit(reason)

if __name__=='__main__':
    require(ROOT.name=='b1_full_274_279_20261213' and __debug__,'Wrong snapshot')
    if sys.argv[1:]==['prepare'] and not (ROOT/'driver.lock').exists():preflight()
    elif sys.argv[1:]==['execute']:
        with (ROOT/'driver.lock').open('x'):execute()
    else:raise SystemExit('Specify prepare or execute')

