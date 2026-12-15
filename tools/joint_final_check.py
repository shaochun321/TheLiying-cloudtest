"""Small synthetic fixtures only. No process launches."""
import json
from pathlib import Path
import tempfile
import numpy as np
from reconstruction.joint_preflight import (OUT,FINAL,J,TAGS,verify_seal,require,
    inspect_model,evidence,archive_closed,stage,sha)
from tools.joint_supervisor import inspect_header,finish,score
from tools.joint_op import release,check_op
from tools.joint_io import measure
from tools.archive193 import save


def reject(fn,*args):
    try:
        fn(*args)
    except ValueError as exc:
        return str(exc)
    raise AssertionError('unexpected acceptance')


def fixture(names,data):
    head = f'Flags: real\nNo. Variables: {len(names)}\nNo. Points: {len(data)}\nVariables:\n'
    for i,name in enumerate(names):
        kind = 'current' if name.startswith('i(') else 'voltage'
        head += f'{i} {name} {kind}\n'
    return (head+'Binary:\n').encode()+data.astype('<f8').tobytes()


def check():
    verify_seal()
    require(evidence()==json.loads((OUT/'FREEZE.json').read_text()),'evidence')
    require(inspect_model()==json.loads((OUT/'MODEL.json').read_text()),'model')
    for tag in TAGS:
        deck=(FINAL/(tag+'.cir')).read_text()
        original=(OUT/(tag+'.cir')).read_text()
        require(deck.split('write READY_OP.raw')[0]==original.split('write READY_OP.raw')[0],'OP')
        require(deck.count('let ready_')==117 and deck.count('run accepted.raw')==1,'protocol')
        saves=deck.split('delete all\n')[1].split('echo TG3_READY_GATE')[0]
        require(saves==(OUT/'OBSERVE_805.inc').read_text().replace('.save ','save '),'saves')
    report=dict(synthetic=True,starts=0,base=290,resources=measure(FINAL),
                freeze_sha256=sha(FINAL/'FINAL_FREEZE.json'))
    with tempfile.TemporaryDirectory() as tmp:
        job=Path(tmp)/'run-300'
        job.mkdir()
        spec=(OUT/'CURRENTS.json').read_bytes()
        (job/'CURRENTS.json').write_bytes(spec)
        gates=['warm_ready']+[f'ready_{i}' for i in range(117)]
        names=gates+list(json.loads(spec))
        data=np.ones((1,len(names)))
        op=job/'READY_OP.raw'
        op.write_bytes(fixture(names[:-1],data[:,:-1]))
        report['missing_Id']=reject(release,job)
        data[0,-1]=np.nan
        op.write_bytes(fixture(names,data))
        report['nan_Id']=reject(release,job)
        data[0,-1]=0
        data[0,117]=0
        op.write_bytes(fixture(names,data))
        report['gate']=reject(release,job)
        require(not (job/'approved.cmd').exists(),'failed gate released')
        data[0,117]=1
        op.write_bytes(fixture(names,data))
        release(job)
        raw=job/'accepted.raw'
        names=json.loads((OUT/'COLUMNS.json').read_text())
        a=np.zeros((25,len(names)))
        a[:,0]=np.linspace(0,2.4,25)
        b=fixture(names,a)
        raw.write_bytes(b.split(b'Binary:')[0]+b'Bin')
        require(inspect_header(raw) is None,'partial')
        raw.write_bytes(b.replace(b'[id]) current',b'[id]) voltage',1))
        report['wrong_type']=reject(inspect_header,raw)
        raw.write_bytes(b.replace(b'No. Points: 25',b'No. Points: 0 ').split(b'Binary:\n')[0]+b'Binary:\n')
        require(len(inspect_header(raw))==806,'live header')
        log=job/'solver.log'
        log.write_text('TG3_READY_OP_ATTEMPTED\nNo. of Data Rows : 1\nTG3_READY_GATE 1\nTG3_OP_VERIFIED\nTG3_READY_TRANSIENT_STARTED\nNo. of Data Rows : 25\n')
        for label,last in [('reverse',1.),('early',2.35)]:
            a[-1,0]=last
            raw.write_bytes(fixture(names,a))
            report[label]=reject(finish,job,0)
        raw.write_bytes(b[:-1])
        report['short']=reject(finish,job,0)
        raw.write_bytes(b)
        report['complete']=finish(job,0)
        archive_closed(job)
        score(job)
        require((job/'scores/events.json').is_file(),'readout')
        log.write_text(log.read_text()+'Error: fixture\n')
        report['log']=reject(finish,job,0)
    save(FINAL/'OFFLINE_CHECK.json',report)
    print(report)


if __name__=='__main__':
    check()
