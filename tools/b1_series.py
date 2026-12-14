"""One pass over a locally approved B1 queue. No retries, cloud operations or changes to decks."""
from datetime import datetime, timezone, timedelta
from pathlib import Path
import fcntl
import json
import os
import platform
import re
import shutil
import signal
import subprocess
import sys
import tempfile
import time
import traceback

import numpy as np
import zstandard
from reconstruction.b1_audit import PLAN, CONTRACT, LIMITS
from reconstruction.b1_guard import memory_usage, capacity, fits, Progress, WORKSPACE_FLOOR, ARCHIVE_MARGIN
from reconstruction.compose import HOST, HERE
from reconstruction.native_archive import load_raw
from reconstruction.regression import score_directory
from reconstruction.verify import require
from tools.b1_capture import Capture, save, sha, read, progress

ROOT = HERE.parent.parent
BIN = HOST/'native/bin/ngspice'
TICKS = [10,20,30,20,10]


def now():
    return datetime.now(timezone(timedelta(hours=8))).isoformat(timespec='seconds')


def snapshot():
    return {str(p.relative_to(ROOT)):sha(p) for top in ['project','build'] for p in (ROOT/top).rglob('*')
            if p.is_file() and '__pycache__' not in p.parts}


def append(path,row):
    with path.open('a') as f:
        f.write(json.dumps(row,ensure_ascii=False,allow_nan=False)+'\n')
        f.flush()
        os.fsync(f.fileno())


def state(phase, **detail):
    starts = sorted(read(p)['run'] for p in ROOT.glob('run-*/START.json'))
    prior = read(ROOT/'PREFLIGHT.json')['prior_native']
    save(ROOT/'STATE.json',dict(stage=phase,Beijing=now(),driver_pid=os.getpid(),native_total=prior+len(starts),
            actual_starts=starts,**detail))
    print(now(),phase,starts,flush=True)


def proc_fields(pid):
    try:
        fields = Path(f'/proc/{pid}/stat').read_text().rsplit(') ',1)[1].split()
        return dict(start_ticks=int(fields[19]),cpu_s=(int(fields[11])+int(fields[12]))/os.sysconf('SC_CLK_TCK'),
                    rss_bytes=int(fields[21])*os.sysconf('SC_PAGE_SIZE'))
    except (FileNotFoundError,ProcessLookupError):
        return {}


def precheck(case):
    frozen = read(ROOT/'PREFLIGHT.json')
    require(snapshot()==frozen['frozen'], 'Changed source or build')
    require(sha(BIN)==PLAN['backend_sha256'] and os.access(BIN,os.X_OK),'Backend identity or permissions')
    for p in Path('/proc').glob('[0-9]*/comm'):
        try:
            require(p.read_text().strip()!='ngspice','Another native solver running')
        except (FileNotFoundError,ProcessLookupError):
            pass
    resources = capacity(ROOT)
    resources['current_fit'] = fits(resources['workspace_free'],resources['scratch_free'],resources['memory_headroom'],
         case['proposed_raw_cap_MB']*1000000,case['conditional_estimate_pack_bytes'],
         resources['shared_filesystem'],resources['scratch_fs']=='tmpfs')
    require(resources['current_fit']=='FITS_ESTIMATE','Insufficient resources '+resources['current_fit'])
    return resources


def record_log(folder,proc,elapsed,stop):
    log = (folder/'ngspice.log').read_text(errors='replace')
    counts = {k:len(re.findall('^'+tag+r'\s*$',log,re.M)) for k,tag in
              [('OP','TG3_READY_OP_ATTEMPTED'),('DC','B1_DC_ATTEMPTED'),('TRAN','TG3_READY_TRANSIENT_STARTED')]}
    errors = [x for x in log.splitlines() if re.search(
        r'timestep too small|aborted|fatal error|doanalyses:|^Error:|no such vector|unknown parameter',x,re.I)]
    warnings = [x for x in log.splitlines() if x.lower().startswith('warning:')]
    rec = dict(started=True,pid=proc.pid,returncode=proc.returncode,wall_s=elapsed,stop=stop,
             counts=counts,klu='Using KLU as Direct Linear Solver' in log,errors=errors,warnings=warnings,
             finished_Beijing=now(),log_sha256=sha(folder/'ngspice.log'))
    save(folder/'EXECUTION.json',rec)
    save(folder/'ANALYSIS_COUNTS.json',counts)
    return rec


def supervise(folder,scratch,n,case,*,reserve=None):
    floor=WORKSPACE_FLOOR if reserve is None else reserve
    begin = time.monotonic()
    raw = scratch/'accepted.raw'
    monitor = Progress()
    archive,stop = None,None
    next_at = TICKS[0]*60
    tick = 0
    (folder/'CHECKPOINTS.jsonl').touch(exist_ok=False)
    with (folder/'ngspice.log').open('xb') as log:
        proc = subprocess.Popen([str(BIN),'-b','BENCH.cir'],cwd=scratch,stdin=subprocess.DEVNULL,
                        stdout=log,stderr=subprocess.STDOUT,start_new_session=True)
        try:
            info = dict(run=n,case=case['case'],pid=proc.pid,driver_pid=os.getpid(),Beijing=now(),
                    epoch=time.time(),scratch=str(scratch),deck_sha256=sha(scratch/'BENCH.cir'),
                    solver_sha256=sha(BIN),initial_proc=proc_fields(proc.pid))
            save(folder/'START.json',info)
            append(ROOT/'STARTS.jsonl',info)
            state('NATIVE',run=n,case=case['case'],pid=proc.pid)
            while proc.poll() is None:
                seconds = time.monotonic()-begin
                status = proc_fields(proc.pid)
                rows,sim = progress(raw)
                classification = monitor.update(seconds,sim,rows,status.get('cpu_s',monitor.cpu))
                free = shutil.disk_usage(ROOT).free
                room = shutil.disk_usage(scratch).free
                mem_used,limit = memory_usage()
                if free <= floor+(64<<20):
                    stop='WORKSPACE_RESERVE'
                elif room < ARCHIVE_MARGIN or (limit!='max' and int(limit)-mem_used < ARCHIVE_MARGIN):
                    stop='SCRATCH_OR_MEMORY_RESERVE'
                elif (ROOT/'STOP_REQUEST').exists():
                    stop='ORDERLY_STOP_REQUEST'
                if rows and not stop:
                    if archive is None:
                        archive=Capture(raw,folder/'archive',floor)
                    archive.sync()
                hb = dict(run=n,case=case['case'],pid=proc.pid,Beijing=now(),wall_s=seconds,
                          last_flushed_s=sim,rows=rows,target_s=case['stop_s'],progress=classification,
                          archived_rows=archive.done if archive else 0, workspace_free=free,scratch_free=room,
                          memory_current=mem_used,raw_bytes=raw.stat().st_size if raw.exists() else 0,
                          stop=stop,**status)
                save(folder/'HEARTBEAT.json',hb)
                if seconds>=next_at:
                    append(folder/'CHECKPOINTS.jsonl',hb)
                    tick=(tick+1)%len(TICKS)
                    next_at+=60*TICKS[tick]
                if stop:
                    break
                try:
                    proc.wait(timeout=10)
                except subprocess.TimeoutExpired:
                    pass
        except BaseException:
            stop='SUPERVISOR_ERROR'
            raise
        finally:
            if proc.poll() is None:
                proc.send_signal(signal.SIGINT)
                try:
                    proc.wait(timeout=15)
                except subprocess.TimeoutExpired:
                    proc.kill()
                    proc.wait()
            execution=record_log(folder,proc,time.monotonic()-begin,stop)
            if (scratch/'READY_OP.raw').exists():
                shutil.copyfile(scratch/'READY_OP.raw',folder/'READY_OP.raw')
    state('ARCHIVING',run=n)
    if not raw.exists() or not raw.stat().st_size:
        return execution,None
    if archive is None:
        archive=Capture(raw,folder/'archive',floor)
    identity=archive.finish()
    save(folder/'RAW_IDENTITY.json',identity)
    return execution,identity


def charge_review(result):
    # This is only an eligibility check for further functional measurements.
    # An unrecorded Gear order is not inferred as the actual one.
    disposition=result['disposition']
    if disposition!='REVIEW_GEAR_BEFORE_FUNCTION_ONLY_CONTINUATION':
        return dict(decision=disposition)
    tolerance=LIMITS['membrane_capacitor_audit_C']
    errors={d:x['min_of_two_abs_sum_C']+x['first_step_bdf1_error_C'] for d,x in result['gear'].items()}
    review=all(np.isfinite(v) and v<=tolerance for v in errors.values())
    return dict(decision='ELIGIBLE_FUNCTION_ONLY' if review else disposition,compatibility_error_sum_C=errors,
                bound_C=tolerance,original_charge=result['original_charge'],exact_order='UNMEASURED',
                interpretation='Compatibility only. Neither KCL proof nor attribution of all charge error.')


def extra(folder):
    op=load_raw(folder/'READY_OP.raw',op=True)
    raw=load_raw(folder/'accepted.raw')
    save(folder/'OPERATING_POINT.json',{k:float(v[0]) for k,v in op.items()})
    delta={k:float(raw[k][0]-op[k][0]) for k in PLAN['op_voltages']}
    save(folder/'TRANSIENT_ORIGIN_CHECK.json',dict(time_s=float(raw['time'][0]),difference_V=delta))
    t=raw['time']
    stats={}
    for phase,m in [('startup',t<.0001),('rest',(t>=.0001)&(t<.2)),('active_and_recovery',t>=.2)]:
        dt=np.diff(t[m])
        if len(dt):
            stats[phase]=dict(rows=len(dt)+1,minimum_s=float(dt.min()),median_s=float(np.median(dt)),
                              maximum_s=float(dt.max()),fraction_below_100ns=float(np.mean(dt<1e-7)))
    save(folder/'NUMERICAL_STATS.json',stats)


def attempt(n,case):
    resources=precheck(case)
    folder=ROOT/f'run-{n}'
    name='b1-'+case['case']
    shutil.copytree(ROOT/'build'/name,folder)
    save(folder/'CAPACITY.json',resources)
    build=read(folder/'BUILD.json')
    require(build['identity']['bench']==case['full_deck_sha256'] and build['source']['phase_windows_s']==case['window'],
            'Case binding')
    scratch=Path(tempfile.mkdtemp(prefix=f'liy-b1-{n}-',dir='/tmp'))
    for filename,digest in build['files'].items():
        shutil.copyfile(folder/filename,scratch/filename)
        require(sha(scratch/filename)==digest,'Scratch source drift')
    save(folder/'RUNTIME.json',dict(scratch=str(scratch),mode='private tmpfs; streaming write-through archive'))
    execution,identity=supervise(folder,scratch,n,case)
    summary=dict(run=n,case=case['case'],integrity='UNMEASURED',function='UNMEASURED',science='UNMEASURED',
                 wall_s=execution['wall_s'],decision='STOP',last_s=identity and identity['last_time_s'])
    if identity is None or not identity['header_count_consistent'] or execution['stop'] or execution['returncode']!=0 or execution['errors']:
        summary.update(integrity='FAIL',reason=execution['stop'] or 'NATIVE_OR_RAW_INCOMPLETE')
        save(folder/'RESULT.json',summary)
        return summary
    state('SCORING',run=n)
    link=folder/'accepted.raw'
    link.symlink_to(scratch/'accepted.raw')
    try:
        require(snapshot()==read(ROOT/'PREFLIGHT.json')['frozen'],'Source changed during execution')
        raw=load_raw(link)
        require(set(raw)==set(CONTRACT['expected']),'Actual observation set')
        del raw
        score=score_directory(case['case'],folder)
        save(folder/'SCORE.json',score)
        review=charge_review(score)
        save(folder/'ADVANCEMENT.json',review)
        if score['integrity']=='PASS':
            extra(folder)
            save(folder/'MODEL_DOMAIN.json',score['domain'])
            save(folder/'NUMERICAL_AUDIT.json',dict(common=score['common'],gear=score['gear']))
            summary.update(original_charge=score['original_charge'],original_failed=score['original_failed'],
                         domain=score['domain']['result'],common_kcl=score['common']['normalized_status'])
        summary.update(integrity=score['integrity'],function=score['function'],science=score['science'],
                       decision=review['decision'],rows=identity['complete_records'])
        save(folder/'RESULT.json',summary)
    finally:
        link.unlink()
    # Only release this run's verified scratch duplicate after the evidence is on persistent storage.
    require(sha(scratch/'accepted.raw')==identity['reconstructed_raw_sha256'] and
            sha(folder/'archive/native-columns.zstpack')==identity['pack_sha256'],'Scratch preservation')
    for path in scratch.iterdir():
        if path.name!='accepted.raw':
            require(sha(path)==sha(folder/path),'New scratch evidence, retain')
    shutil.rmtree(scratch)
    save(folder/'SCRATCH_RELEASE.json',dict(only_current_duplicate=True,archive_verified=True,Beijing=now()))
    return summary


def run():
    config=read(ROOT/'PREFLIGHT.json')
    require(config['queue']==PLAN['queue'] and len(PLAN['queue'])==len(config['numbers'])==4,'Queue mismatch')
    require(not (ROOT/'STATE.json').exists() and not list(ROOT.glob('run-*')),'Already attempted')
    (ROOT/'STARTS.jsonl').touch(exist_ok=False)
    results=[]
    reason=None
    state('STARTING')
    try:
        for n,case in zip(config['numbers'],PLAN['queue'],strict=True):
            if (ROOT/'STOP_REQUEST').exists():
                reason='STOP_REQUEST'
                break
            result=attempt(n,case)
            results.append(result)
            if result['decision']!='ELIGIBLE_FUNCTION_ONLY':
                reason=result['decision']
                break
    except Exception as exc:
        reason=f'{type(exc).__name__} {exc}'
        (ROOT/'EXCEPTION.log').write_text(traceback.format_exc())
    starts=[json.loads(line)['run'] for line in (ROOT/'STARTS.jsonl').read_text().splitlines()]
    final=dict(starts=starts,native_total=config['prior_native']+len(starts),results=results,stop_reason=reason,
               unstarted=[n for n in config['numbers'] if n not in starts],terminal_ledger='UNMEASURED',
               full_energy='UNMEASURED',Beijing=now())
    save(ROOT/'FINAL_RESULT.json',final)
    state('HALTED' if reason else 'CLOSED',stop_reason=reason)
    if reason:
        print(reason,flush=True)


if __name__=='__main__':
    require(sys.argv[1:]==['execute'] and __debug__ and (ROOT/'PREFLIGHT.json').is_file(),'Frozen batch only')
    with (ROOT/'driver.lock').open('x') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        run()
