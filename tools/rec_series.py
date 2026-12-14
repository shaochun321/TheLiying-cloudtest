"""One pass over the frozen paired single event and six B controls. No retry path."""
import difflib
import io
import os
import platform
import sys
import traceback
from pathlib import Path
import numpy as np
from reconstruction.rec_bench import make_deck, single_world, SINGLE
from reconstruction.stone_bench import build, TESTS, GEOMETRY, LIB, OSDI, stone_actuation
from reconstruction.verify import require
from tools.b1_series import ROOT, snapshot, now, PLAN, capacity, BIN, sha, save, read, TICKS, state, precheck
from tools.stone_series import trial
from tools import archive193

NAME='b1_rec_264_271_20261213'
PLAN_ORDER=[('single','aqb',None),('single','rec',None),('reversal','rec',259),
            ('sustained','rec',255),('withdraw','rec',257),('mixed','rec',261),
            ('gravity','rec',263),('common','rec',253)]
ESTIMATE=dict(proposed_raw_cap_MB=650, conditional_estimate_pack_bytes=120000000)


def plan():
    up=ROOT/'upstream'
    old=read(up/'FINAL_RESULT.json')
    require(old['native_total']==259 and old['starts']==list(range(252,264)) and not old['unstarted'], 'Prior ledger')
    require(sha(BIN)==PLAN['backend_sha256'] and sha(Path(archive193.__file__))==PLAN['codec_sha256'],'Binary or codec')
    source=up/'single'
    if not source.exists():
        data,info=single_world()
        source.mkdir()
        (source/'WORLD_3D_STATES.npz').write_bytes(data)
        save(source/'ORIGIN.json',info)
    queue=[]
    for case,readout,base in PLAN_ORDER:
        n=264+len(queue)
        to=ROOT/'build'/f'run-{n}'
        to.mkdir(parents=True,exist_ok=True)
        seed=up/f'run-{base or 257}'
        spec=TESTS[case] if base else SINGLE
        data=((seed if base else source)/'WORLD_3D_STATES.npz').read_bytes()
        meta=read(seed/'MECHANICAL_PREFLIGHT.json') if base else read(source/'ORIGIN.json')
        with np.load(io.BytesIO(data)) as w:
            act,geometry=stone_actuation(w,'xy')
            diff=w['ot_xplus_specific_force_m_s2']-w['ot_xminus_specific_force_m_s2']
            mean=(w['ot_xplus_specific_force_m_s2']+w['ot_xminus_specific_force_m_s2'])*.5
            require(abs(w['time_s'][-1]-spec['stop'])<1e-12 and
                    max(abs(diff-2*GEOMETRY['sensor_radius_m']*w['alpha_rad_s2'][:,2]))<1e-10,'World projection')
        if base:
            require(act==(seed/'ACTUATION.inc').read_bytes() and geometry==meta['position_axis'],'Physical input differs')
            require(read(seed/'BUILD.json')['windows']=={k:list(v) for k,v in spec['windows'].items()},'Window drift')
        else:
            meta.update(position_axis=geometry,diff_range_m_s2=[float(diff.min()),float(diff.max())],
                        common_range_m_s2=[float(mean.min()),float(mean.max())])
        meta.update(world_reused_from=base or 'paired single',world_integrations_this_job=0)
        ref=(seed/'BENCH.cir').read_bytes()
        require(build('B',spec['stop'])[0]==ref,'Unexpected reference deck')
        deck,obs=make_deck(readout,spec['stop'])
        text=deck.decode()
        require(text.count('\n.tran ')==text.count('\nrun accepted.raw\n')==text.count('\nop\n')==1,'Analysis count')
        require(not any(s in text.lower() for s in ('.nodeset ','.ic ',' uic','if warm_ready','xg_xy_')), 'Scope drift')
        changes=difflib.unified_diff(ref.decode().splitlines(True),text.splitlines(True),
                 fromfile=f'run-{base or 257}/BENCH.cir',tofile=f'run-{n}/BENCH.cir')
        (to/'DECK.diff').write_text(''.join(changes))
        payload={'WORLD_3D_STATES.npz':data,'ACTUATION.inc':act,'BENCH.cir':deck}
        for name in (LIB,OSDI):
            payload[name]=(ROOT/'upstream/models'/name).read_bytes()
            require(sha(up/'models'/name)==read(seed/'BUILD.json')['sha256'][name],'Model drift')
        for k,b in payload.items():
            (to/k).write_bytes(b)
        save(to/'MECHANICAL_PREFLIGHT.json',meta)
        save(to/'STRUCTURAL_PREFLIGHT.json',obs)
        entry=dict(run=n,case=case,variant='B',readout=readout,reference_run=base,stop_s=spec['stop'],
                   windows=spec['windows'],sha256={k:sha(to/k) for k in payload},
                   runtime_inputs=[LIB,OSDI,'BENCH.cir','ACTUATION.inc'])
        save(to/'BUILD.json',entry)
        queue.append(entry)
    for k in ('WORLD_3D_STATES.npz','ACTUATION.inc'):
        require(queue[0]['sha256'][k]==queue[1]['sha256'][k],'Unpaired input')
    env=capacity(ROOT)
    for k in ('estimated_pack_bytes','shortfall_bytes','serial_retention'):
        env.pop(k)
    save(ROOT/'PREFLIGHT.json',dict(prior_native=old['native_total'],numbers=[x['run'] for x in queue],
       queue=queue,max_starts=len(queue),retry=False,checkpoint_minutes=TICKS,new_world_integrations=1,
       previous_unstarted=read(up/'PREFLIGHT.json')['previous_unstarted'],preparation=now(),backend_sha256=sha(BIN),
       resources=env,frozen=snapshot(),python=sys.version,platform=platform.platform(),estimates_per_job=ESTIMATE,
       contract_sha256=sha(ROOT/'project/docs/REC_READOUT.md'),upstream={str(p.relative_to(ROOT)):sha(p) for p in up.rglob('*') if p.is_file()},
       scope='Reduced B bench with passive G0 equivalent. No wall or RAW size timeout. Independent functional results.'))
    print('preflight',precheck(ESTIMATE)['current_fit'],env,flush=True)


def run():
    config=read(ROOT/'PREFLIGHT.json')
    require(config['numbers']==list(range(264,272))==[a['run'] for a in config['queue']] and
            [(a['case'],a['readout'],a['reference_run']) for a in config['queue']]==PLAN_ORDER,'Queue mismatch')
    require(not list(ROOT.glob('run-*')) and not (ROOT/'STATE.json').exists(),'No repeat dispatch')
    require(all(sha(ROOT/k)==h for k,h in config['upstream'].items()),'Changed baseline')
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
            print(now(),result['run'],result['hardware'],result['function'],result['membrane'],flush=True)
    except Exception as exc:
        reason=f'{type(exc).__name__} {exc}'
        (ROOT/'EXCEPTION.log').write_text(traceback.format_exc())
    starts=[read(ROOT/f"run-{job['run']}"/'START.json')['run'] for job in config['queue']
            if (ROOT/f"run-{job['run']}"/'START.json').exists()]
    final=dict(starts=starts,native_total=config['prior_native']+len(starts),results=results,stop_reason=reason,
               unstarted=[n for n in config['numbers'] if n not in starts],terminal_ledger='UNMEASURED',
               full_network='UNMEASURED',full_energy='UNMEASURED',Beijing=now())
    save(ROOT/'FINAL_RESULT.json',final)
    state('HALTED' if reason else 'CLOSED',stop_reason=reason)
    if reason:
        raise RuntimeError(reason)


if __name__=='__main__':
    require(ROOT.name==NAME and __debug__ and sys.argv[1:] in (['prepare'],['execute']),'Frozen rec bench only')
    if sys.argv[1]=='prepare':
        require(not (ROOT/'driver.lock').exists(),'Already dispatched')
        plan()
    else:
        with (ROOT/'driver.lock').open('x'):
            run()
