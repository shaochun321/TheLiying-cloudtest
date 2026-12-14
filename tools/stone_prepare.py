"""Freeze exactly one common World pair per stimulus before any SPICE child."""
import io, platform, sys
from pathlib import Path
import numpy as np
from reconstruction.stone_bench import (TESTS, GEOMETRY, HARDWARE, LIB, OSDI, Q1, HOST,
    HERE, world, build, stone_actuation, require, read_json)
from tools.b1_series import ROOT, snapshot, now, PLAN, capacity, BIN, sha, save, read, TICKS
from tools import archive193


def prepare():
    prior=read(ROOT/'upstream/FINAL_RESULT.json')
    require(prior['native_total']==247 and prior['unstarted']==[250,251],'Prior ledger mismatch')
    require(sha(BIN)==PLAN['backend_sha256'] and sha(Path(archive193.__file__))==PLAN['codec_sha256'],'Binary or codec')
    inputs=(LIB,OSDI,'BENCH.cir','ACTUATION.inc')
    queue=[]
    for name,spec in TESTS.items():
        data,info=world(name)
        with np.load(io.BytesIO(data)) as x:
            act,geometry=stone_actuation(x,'xy')
            t=x['time_s']
            plus,minus=(x['ot_'+k+'_specific_force_m_s2'] for k in ('xplus','xminus'))
            diff=plus-minus
            mean=(plus+minus)/2
            require(abs(t[-1]-spec['stop'])<1e-12 and
                np.max(abs(diff-2*GEOMETRY['sensor_radius_m']*x['alpha_rad_s2'][:,2]))<1e-10,'World projection')
            if name=='reversal':
                require(diff.min()<0<diff.max() and x['omega_rad_s'][:,2].min()<0,'Missing reversal')
            if name=='gravity':
                require(mean.min()>9.7,'No gravity projection')
            info.update(diff_range_m_s2=[float(diff.min()),float(diff.max())],common_range_m_s2=[float(mean.min()),float(mean.max())],
                        position_axis=geometry,body=GEOMETRY)
        for v in 'AB':
            n=252+len(queue)
            target=ROOT/'build'/f'run-{n}'
            target.mkdir(parents=True)
            bench,binding=build(v,spec['stop'])
            payload={'ACTUATION.inc':act,'WORLD_3D_STATES.npz':data,'BENCH.cir':bench,
                     LIB:(Q1/'models'/LIB).read_bytes(),OSDI:(HOST/'native/models'/OSDI).read_bytes()}
            for file,contents in payload.items():
                (target/file).write_bytes(contents)
            frozen=read_json('frozen.json')
            require(all(sha(target/k)==frozen['common_files'][k] for k in [LIB,OSDI]),'Model drift')
            if spec.get('source'):
                require(sha(target/'ACTUATION.inc')==frozen['cases']['b1-'+spec['source']]['actuation'],'Stimulus drift')
            require(len(binding['expected'])==len(set(binding['expected'])),'Column collision')
            require(bench.count(b'\n.tran ')==bench.count(b'\nrun accepted.raw\n')==bench.count(b'\nop\n')==1,'Analysis count')
            require(len(binding['domain_devices'])==122 and b'Xg_xy_' not in bench,'Scope drift')
            require((b'R_baseline_exchange ' in bench)==(v=='A') and (b'bridge_center' in bench)==(v=='B'),'Candidate mix')
            save(target/'MECHANICAL_PREFLIGHT.json',info)
            save(target/'STRUCTURAL_PREFLIGHT.json',binding)
            item=dict(run=n,case=name,variant=v,stop_s=spec['stop'],windows=spec['windows'],
                      sha256={k:sha(target/k) for k in payload},runtime_inputs=inputs)
            save(target/'BUILD.json',item)
            queue.append(item)
        for key in ['WORLD_3D_STATES.npz','ACTUATION.inc']:
            require(queue[-2]['sha256'][key]==queue[-1]['sha256'][key],'Pair mismatch')
    require(len(queue)==12,'Count')
    env=capacity(ROOT)
    for k in ['serial_retention','estimated_pack_bytes','shortfall_bytes']:
        env.pop(k)
    save(ROOT/'PREFLIGHT.json',dict(prior_native=prior['native_total'],numbers=[x['run'] for x in queue],
       queue=queue,max_starts=len(queue),retry=False,checkpoint_minutes=TICKS,hardware=HARDWARE,
       new_world_integrations=3,preparation=now(),backend_sha256=sha(BIN),resources=env,
       previous_unstarted=prior['unstarted'],frozen=snapshot(),python=sys.version,platform=platform.platform(),
       scope='Reduced bench only. No full G0, common load, independent terminal KCL or energy qualification. No rate or wall timeout.',
       rules='All valid cases continue independently even after functional FAIL. Stop on technical or preservation fault. No retry.'))
    print('Prepared',len(queue),'decks',env,flush=True)

if __name__=='__main__':
    require(ROOT.name=='b1_ab_252_263_20261213','Use frozen workspace')
    prepare()
