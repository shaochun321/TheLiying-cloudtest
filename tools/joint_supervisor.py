"""One authorized series on a provisioned volume. No retries or solver probes."""
import argparse
import fcntl
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import time
import numpy as np
from reconstruction.joint_preflight import (OUT, FINAL, ROOT, stage, archive_closed,
    validate_columns, verify_seal, require, read_header, sha)
from reconstruction.joint_readout import export, contrasts, MODES
from tools.archive193 import ArchiveVectors, save
from tools.joint_io import QUEUE, measure
from tools.joint_op import check_op

WINDOWS = dict(rest=(0,.2), outbound=(.2,.8), returning=(.8,1.4),
               recovery=(1.4,2.4), tail=(2.3,2.4))


def journal(path, **row):
    with path.open('a') as f:
        f.write(json.dumps(dict(timestamp=time.time(), **row))+'\n')
        f.flush()
        os.fsync(f.fileno())


def sample(job):
    raw = job/'accepted.raw'
    cg = Path('/sys/fs/cgroup')
    journal(job/'resources.jsonl', free=shutil.disk_usage(job).free,
            memory=int((cg/'memory.current').read_text()),
            memory_peak=int((cg/'memory.peak').read_text()) if (cg/'memory.peak').exists() else None,
            raw_bytes=raw.stat().st_size if raw.exists() else 0)


def inspect_header(raw):
    if not raw.exists():
        return None
    with raw.open('rb') as f:
        data = f.read(2_000_000)
    if b'Binary:\n' not in data:
        require(len(data)<2_000_000,'header format')
        return None
    columns = validate_columns(raw)
    require(columns['time']==0,'clock position')
    return columns


def finish(job, code):
    log = (job/'solver.log').read_text(errors='replace')
    require(code==0,'solver exit')
    markers = ['TG3_READY_OP_ATTEMPTED','TG3_READY_GATE 1','TG3_OP_VERIFIED','TG3_READY_TRANSIENT_STARTED']
    offsets = [log.find(m) for m in markers]
    require(all(log.count(m)==1 for m in markers) and offsets==sorted(offsets),'start markers')
    require(not re.search(r'(?im)^\s*(?:fatal|error|panic)|simulation interrupted|simulation aborted|timestep too small|no such vector|unknown parameter|singular matrix|failed to converge|doAnalyses:|segmentation fault',log),'solver diagnostics')
    require(check_op(job)==json.loads((job/'OP_CHECK.json').read_text()),'OP record')
    raw = job/'accepted.raw'
    require(inspect_header(raw) is not None,'missing transient header')
    head,names,count = read_header(raw)
    rows = [int(x) for x in re.findall(r'No\. of Data Rows\s*:\s*(\d+)',log)]
    require(rows==[1,count] and count>1,'accepted rows')
    require(raw.stat().st_size==len(head)+8*len(names)*count,'RAW length')
    previous = -np.inf
    with raw.open('rb') as f:
        f.seek(len(head))
        while chunk := f.read(2048*8*len(names)):
            a = np.frombuffer(chunk,dtype='<f8').reshape(-1,len(names))
            require(np.isfinite(a).all() and a[0,0]>previous and (np.diff(a[:,0])>0).all(),'invalid data or clock')
            previous = float(a[-1,0])
    require(abs(previous-2.4)<1e-10,'endpoint')
    return dict(rows=count,end_s=previous,exit_code=code,markers=markers)


def supervise(job,cmd,env,total):
    raw = job/'accepted.raw'
    sample(job)
    with (job/'solver.log').open('xb') as log:
        proc = subprocess.Popen(cmd,cwd=job,env=env,stdout=log,stderr=subprocess.STDOUT)
        try:
            journal(job.parent/'STARTS.jsonl',job=job.name,pid=proc.pid,total=total,
                    freeze=sha(job/'FINAL_FREEZE.json'))
            columns = None
            last = 0
            while True:
                if columns is None:
                    columns = inspect_header(raw)
                    if columns:
                        save(job/'ACTUAL_COLUMNS.json',columns)
                if time.monotonic()-last>=5:
                    sample(job)
                    last = time.monotonic()
                if proc.poll() is not None:
                    break
                time.sleep(1 if columns else .1)
        finally:
            if proc.poll() is None:
                proc.terminate()
            code = proc.wait()
            save(job/'EXIT.json',dict(code=code))
            sample(job)
    result = finish(job,code)
    if columns is None:
        save(job/'ACTUAL_COLUMNS.json',validate_columns(raw))
    save(job/'COMPLETED.json',result)


def edges(t, signal):
    high = signal>0
    return dict(initial=bool(high[0]),rise_s=t[1:][high[1:] & ~high[:-1]].tolist(),
                fall_s=t[1:][~high[1:] & high[:-1]].tolist())


def score(job):
    v = ArchiveVectors(job/'archive')
    t = v['time']
    windows = dict(WINDOWS)
    active = np.ones(len(t),dtype=bool)
    for side in 'lr':
        prefix = side+'_fork_x_gyro'
        active &= v[f'v({prefix}_aqb)'] < .5*v[f'v({prefix}_rail)']
    for i,(start,end) in enumerate(zip(np.flatnonzero(active & ~np.r_[False,active[:-1]]),
                                        np.flatnonzero(active & ~np.r_[active[1:],False]))):
        if end>start:
            windows[f'overlap_{i}']=(float(t[start]),float(t[end]))
    out = job/'scores'
    export(v,out,json.loads((job/'CURRENTS.json').read_text()),windows)
    save(out/'intervals.json',windows)
    events = {}
    for side in 'lr':
        for mode in MODES:
            suffix = f'{side}_{mode}'
            trip = v[f'v(tm_{suffix})']-v[f'v(trip_{suffix})']
            output = v[f'v(tq_{suffix})']-.5*v[f'v(rail_{suffix})']
            for name,signal in [('tm_cross_trip',trip),('tq',output)]:
                events[f'{name}_{suffix}'] = edges(t,signal)
        bus = side+'_fork_x_gyro'
        events[bus+'_aqb_low'] = edges(t,.5*v[f'v({bus}_rail)']-v[f'v({bus}_aqb)'])
    for station in ('xy_xplus','xy_xminus'):
        events[station+'_p'] = edges(t,v[f'v({station}_p)']-.5*v[f'v({station}_rail)'])
    for key in ('sigma_f_q','sigma_r_q','sigma_f_p','sigma_r_p'):
        events[key] = edges(t,v[f'v({key})']-.5*v['v(relation_rail)'])
    save(out/'events.json',events)
    summary = {}
    for key in ('common_load','sigma_f_load','sigma_r_load'):
        x = v[f'v({key})']-v['v(relation_mid)']
        summary[key]=[float(x.min()),float(x.max())]
    save(job/'SCIENCE.json',dict(status='PENDING_CAUSAL_REVIEW',sigma_range_V=summary,
        differential_excitation='UNMEASURED',history='scores/windows.json'))
    return out


def series(parent,authorization):
    require(__debug__ and authorization.strip(),'authorization reference')
    verify_seal()
    require(measure(parent)['full_disk_and_pack_planning_space'],'storage gate')
    with (ROOT/'JOINT_SERIES.lock').open('a') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        ledger = ROOT/'JOINT_SERIES_300_303.json'
        with ledger.open('x') as f:
            json.dump(dict(parent=str(parent),authorization=authorization,base=290),f)
            f.flush()
            os.fsync(f.fileno())
        require(not (parent/'STARTS.jsonl').exists() and
                not any((parent/f'run-{n}').exists() for n,_ in QUEUE),'occupied series')
        completed = []
        folders = {}
        for index,(number,tag) in enumerate(QUEUE):
            phase = 'stage'
            try:
                storage = measure(parent)
                storage.update(authorized=True,additional_starts=index)
                journal(parent/'capacity.jsonl',run=number,storage=storage,
                        prior_pack_bytes=sum((p/'native-columns.zstpack').stat().st_size for p in completed))
                job,cmd,env = stage(parent,completed)
                phase = 'run'
                supervise(job,cmd,env,291+index)
                phase = 'archive'
                meta = archive_closed(job)
                save(job/'ARCHIVED.json',meta)
                sample(job)
                phase = 'score'
                folders[tag] = score(job)
                completed.append(job/'archive')
                sample(job)
            except BaseException as exc:
                journal(parent/'ABORT.jsonl',number=number,phase=phase,error=repr(exc))
                raise
        means = {}
        for side in 'lr':
            for mode in (*MODES,'I'):
                key = side+'_'+mode
                means[key]=contrasts(folders,side,WINDOWS,parent/f'D_{key}.npz',mode)
        save(parent/'CONTRASTS.json',dict(means_V=means,status='PENDING_CAUSAL_REVIEW'))


if __name__=='__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('volume',type=Path)
    parser.add_argument('--authorization',required=True)
    args = parser.parse_args()
    series(args.volume.resolve(strict=True),args.authorization)
