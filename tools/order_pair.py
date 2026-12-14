"""One run per frozen deck. Observer build is separate from the production backend."""
import os,sys,shutil,subprocess,time
from pathlib import Path
from tools.b1_series import now,append,record_log
from tools.b1_capture import read,save,sha
D=Path('/workspace/output/b1_order_272_273_20261213')
old=D.parent/'b1_rec_264_271_20261213'
w=Path('/workspace/work/thermal_g3_kcl_followup_20261207')
binary=w/'ngspice-47-kcl-observe209'
jobs=[(272,265,.20715,.2079),(273,267,.219,.21995)]
def main():
    if not __debug__:raise SystemExit()
    info=read(w/'BUILD_IDENTITY_209.json')
    assert sha(binary)==info['binary_sha256'] and sha(w/'OBSERVATION_ONLY_209.diff')==info['patch_sha256']
    assert read(old/'FINAL_RESULT.json')['native_total']==267
    D.mkdir()
    for name in [binary.name,'BUILD_IDENTITY_209.json','OBSERVATION_ONLY_209.diff','tg3209.inc','review209.py']:
        shutil.copy2(w/name,D/name)
    shutil.copyfile(__file__,D/'order_pair.py')
    for n,b,lo,hi in jobs:
        s=old/f'run-{b}'
        d=D/f'run-{n}'
        d.mkdir()
        job=read(old/'PREFLIGHT.json')['queue'][b-264]
        for k,h in job['sha256'].items():
            shutil.copyfile(s/k,d/k)
            assert sha(d/k)==h
        for k in ['BUILD.json','STRUCTURAL_PREFLIGHT.json','MECHANICAL_PREFLIGHT.json']:
            shutil.copyfile(s/k,d/k)
        save(d/'BINDING.json',dict(run=n,source=b,sha256=job['sha256'],env=dict(TG3_RUN189_TRACE='1',TG3_KCL209_FROM=str(lo),TG3_KCL209_UNTIL=str(hi),TG3_KCL209_HN='sigma_f_vm',TG3_KCL209_HP='sigma_r_vm')))
    save(D/'PREFLIGHT.json',dict(jobs=jobs,prior_native=267,observer=info,reference_backend=read(old/'PREFLIGHT.json')['backend_sha256'],diagnostic_only=True,retry=False))
    for n,b,lo,hi in jobs:
        d=D/f'run-{n}'
        start=time.monotonic()
        with (d/'ngspice.log').open('xb') as log:
            proc=subprocess.Popen([str(D/binary.name),'-b','BENCH.cir'],cwd=d,stdout=log,stderr=subprocess.STDOUT,env={**os.environ,**read(d/'BINDING.json')['env']})
            rec=dict(run=n,pid=proc.pid,Beijing=now(),source=b,native_total=267+n-271,solver_sha256=sha(binary),deck_sha256=sha(d/'BENCH.cir'))
            append(D/'STARTS.jsonl',rec)
            save(d/'START.json',rec)
            save(D/'STATE.json',dict(stage='DIAGNOSTIC',**rec))
            proc.wait()
        ex=record_log(d,proc,time.monotonic()-start,None)
        print(n,ex['returncode'],ex['wall_s'],ex['errors'],flush=True)
        assert not ex['errors'] and not proc.returncode and ex['klu'] and ex['counts']==dict(OP=1,TRAN=1,DC=0)
        assert all((d/k).stat().st_size>0 for k in ['accepted.raw','accepted_order.bin','target_rows.tsv'])
    save(D/'STATE.json',dict(stage='NATIVE_COMPLETE',starts=[j[0] for j in jobs],native_total=269,Beijing=now()))
if __name__=='__main__':main()
