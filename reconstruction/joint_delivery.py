"""Publish local archives only, leaving previous evidence untouched."""
import json,zipfile
from .joint_zx import ROOT,HERE,D,RZ,T,OLD,SOURCE,save,digest,require,freeze,LIB
from .fork_delivery import source_files

def archive(name,files):
    path=ROOT/(name+'.zip')
    hashes={}
    with zipfile.ZipFile(path,'w',zipfile.ZIP_DEFLATED,compresslevel=2) as z:
        for key,p in files.items():
            data=p.read_bytes()
            hashes[key]=digest(data)
            z.writestr(key,data)
        z.writestr('MANIFEST.json',json.dumps(hashes,indent=2))
    with zipfile.ZipFile(path) as z:
        require(all(digest(z.read(k))==v for k,v in json.loads(z.read('MANIFEST.json')).items()),'hash')
    print(name,len(files),path.stat().st_size)
    return digest(path.read_bytes())

def package():
    out=ROOT/'joint_zx'
    report=HERE.parent/'docs/JOINT_ZX.md'
    require(json.loads((HERE/'protocols/fork_freeze.json').read_text())==freeze(),'freeze')
    src={'source/'+p.name:p for p in source_files()}
    src.update({'source/'+p.name:p for p in HERE.glob('*.py')})
    for sub in ('protocols','cells','circuits'):
        src.update({'source/'+sub+'/'+p.name:p for p in (HERE/sub).iterdir() if p.is_file()})
    src['tests/test_joint_zx.py']=HERE.parent/'tests/test_joint_zx.py'
    src['JOINT_ZX.md']=report
    hist={k:D/k for k in ('PREFLIGHT.json','STARTS.jsonl','FINAL_RESULT.json','REPORT.md','TRAJECTORIES.json')}
    for n in range(296,300):
        for p in (D/f'run-{n}').iterdir():
            if p.suffix in ('.inc','.cir','.json','.log','.lib','.osdi','.raw') and p.name!='accepted.raw':
                hist[str(p.relative_to(D))]=p
    evidence={p.name:p for p in out.iterdir() if p.suffix!='.npz'}
    traces={'joint_zx/'+p.name:p for p in out.glob('*.npz')}
    for folder in (T,RZ):
        traces.update({str(p.relative_to(ROOT)):p for p in folder.rglob('*') if p.is_file()})
    for tag in ('Rp','RplusZ'):
        for p in (OLD/(tag+'_world.npz'),OLD.parent/'bilateral_x_contract_20261213'/(tag+'.npz')):
            traces[str(p.relative_to(ROOT))]=p
    for p in list(SOURCE.glob('Rp_*.npz'))+[SOURCE/'MOUNTS.json',SOURCE/'build/fork/BUILD.json',OLD/'observed.c',OLD/'mems_tuning_fork.c',OLD/'spatial_frontend.py',OLD/'fork.so']:
        traces[str(p.relative_to(ROOT))]=p
    hashes={name+'.zip':archive(name,files) for name,files in [
        ('RUN296_299_SUPPLEMENT',{**src,**hist}),('JOINT_ZX_EVIDENCE',{**src,**evidence}),('JOINT_ZX_TRAJECTORIES',traces)]}
    save(ROOT/'JOINT_ZX_SHA256.json',hashes)

if __name__=='__main__':
    package()
