"""One-time materialization from the approved flat contact table, never edit E2."""
import csv,hashlib,json
from pathlib import Path
w=Path('/workspace'); out=w/'output'; base=out/'E2_X_CDIR_OFFLINE'; contract=out/'E2_F_CONTRACT_319'; dest=out/'E2_F_ABLATION_OFFLINE'
def rows(p):
    with p.open(encoding='utf-8-sig') as f:return list(csv.DictReader(f))
def write(path,items):
    with path.open('x',encoding='utf-8-sig',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=list(items[0]))
        writer.writeheader()
        writer.writerows(items)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def build(i,count):
    case=count['case']
    d=dest/('%02d_'%i+case[2:])
    d.mkdir()
    lines=(base/'E2.inc').read_text().splitlines()
    nets={'rail_cd':'fr_vdd','src_cd':'fr_vsrc','rest_cd':'fr_vrest','0':'0','sf_aqb':'fr_full_sgw12f_op_aqb','tf_aq':'fr_full_pn_op_aq'}
    def local(s):return s[4:] if s.startswith('xcd.') else nets[s]
    db={r['device']:r for r in rows(base/'incidence.csv')}
    obs=rows(base/'observations.csv')
    bindings=rows(base/'bindings.csv')
    supply=rows(base/'supply.csv')
    extra=[]
    for r in rows(contract/'contacts.csv'):
        if r['case']!=case:continue
        pos=int(r['E2_inc_line'])-1
        a=lines[pos].split()
        orig=db[r['target']]
        assert orig['terminals']==r['original_DGSB'] and a[0]==r['target'].split('.')[-1]
        a[2]=local(r['candidate_DGSB'].split()[1])
        lines[pos]=' '.join(a)
        orig['terminals']=r['candidate_DGSB']
        name=r['dummy']; pins=r['dummy_DGSB'].split()
        extra.append(' '.join([name.split('.')[-1],*map(local,pins),r['params']]))
        db[name]=dict(orig,device=name,terminals=r['dummy_DGSB'],origin='proposed_dummy')
        for o in obs:
            if o['candidate_raw_name']==r['Id_column']:o['node_or_DGSB']=orig['terminals']
        bindings=[b for b in bindings if b['device']!=r['target']]
        bindings.append(dict(zip(bindings[0],[pins[1],name,*pins,*r['params'].split()])))
    for s in supply:
        if s['domain']=='cd':s.update(P_count=count['cd_P'],N_count=count['cd_N'])
    k=lines.index('.ends cdir185')
    lines[k:k]=extra
    (d/'E2.inc').write_text('\n'.join(lines)+'\n')
    (d/'BENCH.cir').write_bytes((base/'E2_X_CDIR_f.cir').read_bytes().replace(b'E2_X_CDIR_f',('E2_F_ABLATION_'+case).encode(),1))
    for n,table in [('supply',supply),('observations',obs),('incidence',db.values()),('bindings',bindings)]:write(d/(n+'.csv'),list(table))
    for n in ('f.pwl.inc','ekv26_linux.osdi','c05_ekv26_typ.lib','op_check.py'):(d/n).symlink_to(base/n)
if __name__=='__main__':
    manifest=json.loads((contract/'MANIFEST.json').read_bytes())
    assert len(manifest)==13 and all(sha(contract/k)==v['sha256'] for k,v in manifest.items())
    for i,c in enumerate(rows(contract/'counts.csv'),1):build(i,c)
