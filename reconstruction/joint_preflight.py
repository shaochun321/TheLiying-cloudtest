"""Generate candidate decks and validate stored evidence. No solver invocation."""
from pathlib import Path
import hashlib, json, shutil, zipfile, subprocess, tempfile, re, os
import zstandard
from .joint_zx import ROOT,HERE,D,LIB,sha,save,require,digest
from .full_integration import backend_contract,BACKEND
from .compose import HOST,OSDI
from .verify import hierarchy
from .native_archive import read_header

J=ROOT/'joint_zx'
OUT=ROOT/'joint_preflight'
TAGS=('Rp','Tp','RplusZ','TplusZ')

def evidence():
    expected=json.loads((ROOT/'JOINT_ZX_SHA256.json').read_text())
    freeze={'JOINT_ZX_SHA256.json':sha(ROOT/'JOINT_ZX_SHA256.json')}
    for name,h in expected.items():
        path=ROOT/name
        require(sha(path)==h,name)
        freeze[name]=h
        with zipfile.ZipFile(path) as z:
            hashes=json.loads(z.read('MANIFEST.json'))
            require(len(z.namelist())==len(hashes)+1 and set(z.namelist())==set(hashes)|{'MANIFEST.json'},name)
            for k,v in hashes.items():
                require(digest(z.read(k))==v,k)
                if name=='JOINT_ZX_EVIDENCE.zip':
                    p=HERE/k[7:] if k.startswith('source/') else J/k
                    if k.startswith(('tests/','JOINT_ZX.md')):
                        continue
                elif name=='JOINT_ZX_TRAJECTORIES.zip':
                    p=ROOT/k
                else:
                    continue
                require(sha(p)==v,str(p))
                freeze[str(p.relative_to(ROOT.parent))]=v
    mf=ROOT/'JOINT_ZX_TRAJECTORIES_8M_MANIFEST.json'
    receipts={x['key'].split('/joint-zx/')[1]:x for x in map(json.loads,(ROOT/'JOINT_ZX_8M_COS_RECEIPTS.jsonl').read_text().splitlines())}
    parts=json.loads(mf.read_text())['parts']
    with (ROOT/'JOINT_ZX_TRAJECTORIES.zip').open('rb') as f:
        for i,p in enumerate(parts):
            b=f.read(p['bytes'])
            r=receipts[p['key']]
            require(digest(b)==p['sha256']==r['sha256'] and hashlib.md5(b).hexdigest()==r['etag'],str(i))
        require(not f.read(1) and len(parts)==12,'parts')
    require(sha(mf)==receipts['JOINT_ZX_TRAJECTORIES.zip.parts-8m/MANIFEST.json']['sha256'],'manifest')
    return freeze

def inspect_model():
    pre=json.loads((D/'PREFLIGHT.json').read_text())
    model=HOST/'native/models'/OSDI
    for p in (model,J/LIB):
        require(sha(p)==pre['jobs'][0]['sha'][p.name],p.name)
    backend=backend_contract()
    backend['env']={k:v for k,v in backend['env'].items() if not k.startswith('TG3_KCL209')}
    require(backend==pre['backend'] and os.access(BACKEND/'ngspice',os.X_OK),'backend')
    with tempfile.TemporaryDirectory() as tmp:
        exe=Path(tmp)/'descriptor'
        subprocess.run(['cc','-I'+str(OUT),str(HERE.parent/'tools/joint_descriptor.c'),'-ldl','-o',exe],check=True)
        desc=subprocess.check_output([exe,model],text=True)
    require('Id A Drain current' in desc,'Id')
    old=next(ROOT.glob('*run221*/run-221/accepted.raw.zst'))
    with zstandard.open(old,'rb') as f:
        head=f.read(100000).split(b'Binary:')[0].decode('latin1')
    cols=[l for l in head.splitlines() if '[id]' in l]
    require(sha(model) in (old.parent.parent/'RUN221_CONTRACT.json').read_text(),'prior OSDI')
    return dict(backend=backend,OSDI=sha(model),library=sha(J/LIB),descriptor=desc,run221_header_only=cols)

def validate_columns(path):
    head,names,count=read_header(path)
    expected=json.loads((OUT/'COLUMNS.json').read_text())
    require(len(names)==806 and set(names)==set(expected),'RAW column mismatch')
    units={p[1].lower():p[2] for line in head.decode('latin1').splitlines() if len(p:=line.split())>=3 and p[0].isdigit()}
    require(all(units[n]=='current' for n in names if '[id]' in n),'current units')
    return {n:names.index(n) for n in names}

def decks():
    cards=(J/'JOINT.inc').read_text().splitlines()
    top,mos,aliases,inst=hierarchy(cards)
    require(len(mos)==2878,'device count')
    observation=(J/'OBSERVE.inc').read_text().splitlines()
    gates=[s.split(' = ')[1] for s in (HERE/'protocols/b1.inc').read_text().splitlines() if s.startswith('let ready_')]
    for i in (4,9):
        gates[i]=gates[i].replace('_port)','_hist)')
    supplies={}
    currents={}
    for name,obj in inst.items():
        pins=obj['ports']
        kind=obj['cell']
        if kind=='theta_core':
            for suffix in ('st_mh','st_mp','rm_md','rm_mo'):
                device='nreverse_full_pn_'+suffix
                addr=name+'.'+device
                typ=next(l.split()[5] for l in cards if l.startswith(device+' '))
                require(typ==('nch' if suffix.startswith('st') else 'pch'),addr)
                token='@n.'+addr+'[id]'
                observation.append('.save '+token)
                currents['i('+token+')']=dict(terminals_DGSB=mos[addr],TYPE=1 if typ=='nch' else -1,unit='A')
            gates.extend([f"v({pins['tq']}) < 0.5*v({pins['rail']})",f"abs(v({pins['load']})-v({pins['mid']})) < 0.01"])
            continue
        if kind=='isolated_bias':
            src,rail,por,ref=[pins[k] for k in ('vsrc','rail','por','reverse_iref_n')]
        elif kind in ('fork_g0','g0_sensor'):
            src,rail,por=[pins[k] for k in ('reverse_vsrc','reverse_vdd','reverse_por_hold')]
            ref=name+'.reverse_iref_n'
            u=pins['reverse_front_x_s']
            gates.extend([f"abs(v({u})-v({pins['reverse_sensor_zero']})) < 0.001",
                          f'abs(v({name}.reverse_front_x_m)-v({u})) < 0.001',
                          f'v({name}.reverse_front_p_col_q) < 0.5*v({rail})'])
        else:
            continue
        current=f'i(v.{name}.vreverse_src)'
        require('.save '+current in observation,current)
        supplies[name]=dict(source=src,rail=rail,por=por,iref=ref,current=current)
        gates.extend([f'abs(v({src})-3) < 0.001',f'v({rail}) > 2.9',f'v({por}) < 0.5*v({rail})',
                      f'v({name}.reverse_por_ok) > 0.5*v({rail})',f'v({ref}) > 0',f'v({ref}) < v({rail})'])
    require(len(supplies)==len({s['source'] for s in supplies.values()})==len({s['rail'] for s in supplies.values()})==13,'supplies')
    require(len(currents)==32 and len(observation)==805,'observations')
    names=['time']
    for line in observation:
        token=line.split()[1]
        names.append('i('+token+')' if token.startswith('@') else token)
    require(len(set(names))==806,'duplicate')
    save(OUT/'COLUMNS.json',names)
    save(OUT/'CURRENTS.json',currents)
    save(OUT/'SUPPLY.json',supplies)
    (OUT/'OBSERVE_805.inc').write_text('\n'.join(observation)+'\n')
    proto=(HERE/'protocols/paired.inc').read_text().splitlines()
    gates=list(dict.fromkeys(gates))
    checks=['let warm_ready = 1']
    for i,test in enumerate(gates):
        checks.extend([f'let ready_{i} = {test}',f'let warm_ready = warm_ready * ready_{i}'])
    # OP gets the extra internal bias nodes. Reset only the save list for transient.
    for tag in TAGS:
        lines=['* Candidate '+tag,'.include "JOINT.inc"',f'.include "{tag}.inc"','.temp 20',proto[1],
            '.tran 5e-06 2.4 0 0.000125',*proto[proto.index('.control'):proto.index('op')],
            'save all',*[x[1:] for x in observation[-32:]],'op',*checks,'write READY_OP.raw all',
            'delete all',*[x[1:] for x in observation],*proto[proto.index('echo TG3_READY_GATE $&warm_ready'):]]
        (OUT/f'{tag}.cir').write_text('\n'.join(lines)+'\n')
    return len(gates)

if __name__=='__main__':
    OUT.mkdir(exist_ok=True)
    save(OUT/'FREEZE.json',evidence())
    save(OUT/'MODEL.json',inspect_model())
    print('OP gates',decks())

FINAL=ROOT/'joint_final'

def identity():
    files=[OUT/name for name in ('FREEZE.json','MODEL.json','SUPPLY.json','COLUMNS.json',
           'CURRENTS.json','OBSERVE_805.inc','osdi.h')]
    files.extend([J/'JOINT.inc',J/'BINDINGS.json',J/'OBSERVE.inc',J/LIB,HOST/'native/models'/OSDI,BACKEND/'ngspice'])
    for tag in TAGS:
        files.extend([OUT/(tag+'.cir'),FINAL/(tag+'.cir'),J/(tag+'.inc')])
    files.extend(HERE.glob('*.py'))
    files.extend((HERE/'protocols').glob('*inc'))
    files.extend((HERE.parent/'tools').glob('joint_*.*'))
    files.append(HERE.parent/'tools/archive193.py')
    return {str(p.relative_to(ROOT.parent)):sha(p) for p in files if p.is_file()}

def seal():
    FINAL.mkdir(exist_ok=False)
    for tag in TAGS:
        deck=(OUT/(tag+'.cir')).read_text()
        assert deck.count('let ready_')==117 and deck.count('write READY_OP.raw all')==1
        switch='\n'.join(['write READY_OP.raw all','let op_verified = 0',
                'shell python3 joint_op.py','source approved.cmd','status','delete all'])
        deck=deck.replace('write READY_OP.raw all\ndelete all',switch)
        deck=deck.replace('if warm_ready\n','if warm_ready * op_verified\n  echo TG3_OP_VERIFIED\n  status\n')
        assert deck.count('TG3_OP_VERIFIED')==1
        (FINAL/(tag+'.cir')).write_text(deck)
    save(FINAL/'FINAL_FREEZE.json',identity())

def verify_seal():
    require(identity()==json.loads((FINAL/'FINAL_FREEZE.json').read_text()),'final freeze mismatch')

def stage(parent,completed):
    """Prepare just the next full-disk job. No spawn, no historical deletion."""
    from tools.joint_io import measure,QUEUE
    from tools.joint_archive import blocks
    from tools.archive193 import ArchiveVectors
    verify_seal()
    require(len(completed)<4 and measure(parent)['full_disk_and_pack_planning_space'],'capacity or queue')
    for (number,tag),pack in zip(QUEUE,completed):
        require(pack.parent.name==f'run-{number}','sequence')
        validate_columns(pack/'FINAL_HEADER.bin')
        for chunk in blocks(pack): pass
        require(abs(ArchiveVectors(pack)['time'][-1]-2.4)<1e-10,'endpoint')
    require(evidence()==json.loads((OUT/'FREEZE.json').read_text()),'freeze')
    require(inspect_model()==json.loads((OUT/'MODEL.json').read_text()),'model')
    number,tag=QUEUE[len(completed)]
    job=parent/f'run-{number}'
    job.mkdir(exist_ok=False)
    for p in (J/'JOINT.inc',J/(tag+'.inc'),J/LIB,HOST/'native/models'/OSDI,FINAL/(tag+'.cir'),OUT/'CURRENTS.json',HERE.parent/'tools/joint_op.py',FINAL/'FINAL_FREEZE.json'):
        dest=job/('BENCH.cir' if p.suffix=='.cir' else p.name)
        shutil.copyfile(p,dest)
        require(sha(dest)==sha(p),p.name)
    verify_seal()
    env={k:v for k,v in os.environ.items() if not k.startswith('TG3_') and k!='B1_SHADOW_ONLY'}
    env.update(json.loads((OUT/'MODEL.json').read_text())['backend']['env'])
    return job,[str(BACKEND/'ngspice'),'-b','BENCH.cir'],env

def archive_closed(job):
    """Only call after process exit. Never use for a historical RAW."""
    from tools.joint_archive import start,blocks
    from tools.joint_io import checksum
    from tools.archive193 import ArchiveVectors
    raw=job/'accepted.raw'
    pack=job/'archive'
    require(job.name in {f'run-{i}' for i in range(300,304)} and not pack.exists(),'fresh job')
    cols=validate_columns(raw)
    head,names,count=read_header(raw)
    require(names[0]=='time' and count>1 and raw.stat().st_size==len(head)+6448*count,'raw size')
    sha_raw=checksum(raw)
    save(job/'PRE_ARCHIVE.json',dict(sha256=sha_raw,columns=cols))
    arch=start(raw,pack)
    meta=arch.finish()
    require(meta['reconstructed_raw_sha256']==sha_raw and meta['header_count_consistent'],'archive')
    for block in blocks(pack): pass
    v=ArchiveVectors(pack)
    require(abs(v['time'][-1]-2.4)<1e-10,'endpoint')
    return meta
