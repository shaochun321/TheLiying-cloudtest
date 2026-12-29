"""Decode emitted SPICE decks independently of the CSV-based builder."""
from pathlib import Path
import csv, json, hashlib, re
W=Path('/workspace/output')
U=W/'E2_X_CDIR_OFFLINE'
O=W/'E2_F_ABLATION_OFFLINE'
C=W/'E2_F_CONTRACT_319'
def table(p):
    with p.open(encoding='utf-8-sig') as f:return list(csv.DictReader(f))
def norm(x):return hashlib.sha256(json.dumps(x,separators=(',',':'),sort_keys=True).encode()).hexdigest()
def decode(p):
    text=p.read_text().lower()
    defs={}
    def extract(match):
        typ,ports,body=match.groups()
        assert typ not in defs
        defs[typ]=(ports.split(),body.splitlines())
        return ''
    plain=re.sub(r'^\.subckt +(\w+) +([^\n]+)\n(.*?)^\.ends +\1 *$',extract,text,flags=re.M|re.S)
    graph={}
    def emit(line,prefix='',pins=None):
        words=line.split()
        if not words or words[0].startswith('*'):return
        device,*body=words
        if device.startswith('x'):
            assert not prefix
            terminals,content=defs[body.pop()]
            mapping=dict(zip(terminals,body,strict=True))
            for sub in content:emit(sub,device,mapping)
            return
        assert device[0] in 'nrbcv'
        n=4 if device.startswith('n') else 2
        key=f'{device[0]}.{prefix}.{device}' if prefix else device
        assert key not in graph
        nodes=[pins.get(k,prefix+'.'+k) if prefix and k!='0' else k for k in body[:n]]
        origin='D'
        if prefix=='xcd':origin='proposed_dummy' if '_dummy_' in key else 'RUN185'
        if prefix=='xbias_cd':origin='CD_bias'
        graph[key]=dict(device=key,terminals=' '.join(nodes),parameters=' '.join(body[n:]),origin=origin)
    for line in plain.splitlines():emit(line)
    return graph

def audit():
    out={}
    original=decode(U/'E2.inc')
    assert list(original.values())==table(U/'incidence.csv')
    for count,d in zip(table(C/'counts.csv'),sorted(O.glob('0*_cut_*')),strict=True):
        case=count['case']
        assert d.name[3:]==case[2:]
        assert (d/'BENCH.cir').read_bytes().split(b'\n',1)[1]==(U/'E2_X_CDIR_f.cir').read_bytes().split(b'\n',1)[1]
        db=decode(d/'E2.inc')
        inc=table(d/'incidence.csv')
        assert len(db)==len(inc) and db=={r['device']:r for r in inc}
        cuts=[x for x in table(C/'contacts.csv') if x['case']==case]
        assert set(db)-set(original)=={r['dummy'] for r in cuts}
        assert {k for k in original if original[k]!=db[k]}=={r['target'] for r in cuts}
        for x in cuts:
            assert db[x['dummy']]['terminals']==x['dummy_DGSB'] and db[x['target']]['terminals']==x['candidate_DGSB']
        obs=table(U/'observations.csv')
        for r in obs:
            k=r['candidate_raw_name']
            if k.startswith('i(@'):r['node_or_DGSB']=db[k[3:-5]]['terminals']
        assert obs==table(d/'observations.csv') and len(obs)==1312
        graph=norm(db);mapping=norm({r['candidate_raw_name']:r['node_or_DGSB'] for r in obs})
        assert (graph,mapping)==(count['abstract_connectivity_sha256'],count['abstract_observations_sha256'])
        pwl=sum(line.lower().startswith('v') for line in (d/'f.pwl.inc').read_text().splitlines())
        assert pwl==6 and len(db)+pwl==int(count['all_cards_including_6_PWL'])
        mos=sum(k.startswith('n') for k in db)
        assert mos==int(count['total_MOS'])
        for r in table(d/'bindings.csv'):
            assert r['net']==r['G'] and [r[k] for k in 'DGSB']==db[r['device']]['terminals'].split()
        for m in 'PN':
            num=sum(k.startswith(('n.xcd.','n.xbias_cd.')) and r['parameters'].startswith(m.lower()+'ch ') for k,r in db.items())
            assert num==int(count['cd_'+m])==int(table(d/'supply.csv')[0][m+'_count'])
        out[case]=dict(connectivity=graph,observations=mapping,cards=len(db)+pwl,MOS=mos,columns=len(obs),changed=[r['target'] for r in cuts])
    return out
if __name__=='__main__':print(json.dumps(audit(),indent=2))
