"""One-way small-bench series. All jobs use the locked reconstruction snapshot."""
import fcntl
import json
from pathlib import Path
import os
import shutil
import sys
import tempfile
import traceback
from tools.b1_series import ROOT, save, read, sha, now, supervise, state, precheck, snapshot
from reconstruction.stone_score import evaluate
from reconstruction.verify import require


def trial(case):
    n=case['run']
    src=ROOT/'build'/f'run-{n}'
    folder=ROOT/f'run-{n}'
    require(read(src/'BUILD.json')==case,'Case plan')
    report=precheck(dict(proposed_raw_cap_MB=650,conditional_estimate_pack_bytes=120000000))
    shutil.copytree(src,folder)
    save(folder/'CAPACITY.json',report)
    scratch=Path(tempfile.mkdtemp(prefix=f'stone-{n}-',dir='/tmp'))
    save(folder/'RUNTIME.json',dict(scratch=str(scratch)))
    for k in case['runtime_inputs']:
        shutil.copyfile(folder/k,scratch/k)
        require(sha(scratch/k)==case['sha256'][k],'Stage mismatch')
    rec,ident=supervise(folder,scratch,n,case)
    require(rec['returncode']==0 and not rec['errors'] and not rec['stop'] and rec['klu'] and
            rec['counts']==dict(OP=1,TRAN=1,DC=0),'Native or operating point incomplete')
    require(ident and ident['header_count_consistent'] and ident['final_archive_roundtrip_verified'],'Incomplete RAW')
    state('SCORING',run=n)
    require(all(sha(folder/f)==h for f,h in case['sha256'].items()),'Runtime identity')
    require(snapshot()==read(ROOT/'PREFLIGHT.json')['frozen'],'Frozen source changed')
    score=evaluate(folder,scratch/'accepted.raw')
    save(folder/'SCORE.json',score)
    summary=dict(run=n,case=case['case'],variant=case['variant'],wall_s=rec['wall_s'],
          pack_bytes=ident['archive_pack_bytes'],last_s=score['last_s'],rows=score['rows'],
          functional_failures=score['functional_failures'],function=score['function'],
          hardware=score['hardware'],eligible=score['qualified_bench'],membrane=score['membrane_audit'],
          charge_failures=score['charge_failures'],overlap_s=score['overlap']['seconds'],
          windows={name:{d:dict(spikes=len(w[d]['events_s']),peak_mV=w[d]['peak_V']*1000)
                  for d in 'fr'} for name,w in score['windows'].items()})
    save(folder/'RESULT.json',summary)
    require(sha(scratch/'accepted.raw')==ident['reconstructed_raw_sha256'] and
            sha(folder/'archive/native-columns.zstpack')==ident['pack_sha256'],'Final archive identity')
    if all(p.name=='accepted.raw' or ((folder/p.name).is_file() and sha(p)==sha(folder/p.name))
           for p in scratch.iterdir()):
        shutil.rmtree(scratch)
        save(folder/'SCRATCH_RELEASE.json',dict(only_current_verified_duplicate=True,Beijing=now()))
    return summary


def run():
    config=read(ROOT/'PREFLIGHT.json')
    require(config['numbers']==list(range(252,264))==[a['run'] for a in config['queue']],'Series mismatch')
    require(not list(ROOT.glob('run-*')) and not (ROOT/'STATE.json').exists(),'No repeat dispatch')
    (ROOT/'STARTS.jsonl').touch(exist_ok=False)
    state('STARTING')
    results=[]
    reason=None
    try:
        for case in config['queue']:
            if (ROOT/'STOP_REQUEST').exists():
                reason='STOP_REQUEST'
                break
            result=trial(case)
            results.append(result)
            save(ROOT/'PROGRESS.json',results)
            print(now(),result['run'],result['function'],result['hardware'],result['membrane'],flush=True)
    except Exception as e:
        reason=f'{type(e).__name__} {e}'
        (ROOT/'EXCEPTION.log').write_text(traceback.format_exc())
    starts=[json.loads(line)['run'] for line in (ROOT/'STARTS.jsonl').read_text().splitlines()]
    final=dict(starts=starts,native_total=config['prior_native']+len(starts),results=results,stop_reason=reason,
               unstarted=[n for n in config['numbers'] if n not in starts],terminal_ledger='UNMEASURED',
               full_network='UNMEASURED',full_energy='UNMEASURED',Beijing=now())
    save(ROOT/'FINAL_RESULT.json',final)
    state('HALTED' if reason else 'CLOSED',stop_reason=reason)
    if reason:
        raise RuntimeError(reason)


if __name__=='__main__':
    require(ROOT.name=='b1_ab_252_263_20261213' and sys.argv[1:]==['execute'] and __debug__,'Frozen bench only')
    with (ROOT/'driver.lock').open('x') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        run()
