"""Check the rendered files as a flat circuit, independently of generator line ranges."""
from collections import Counter, defaultdict
from pathlib import Path
import csv, hashlib, json, re, tempfile
import assemble as build
from plan import CASES, ARMS, TARGETS, keys

def assert_eq(x,y,why):
    if x!=y:
        raise ValueError(f'{why} {x} != {y}')

def readcsv(p):
    with p.open() as f:
        return list(csv.DictReader(f))

def verify(d):
    # Rebuild in a new directory without replacing any released file.
    with tempfile.TemporaryDirectory() as td:
        dest=Path(td)/'fresh'
        build.build(dest)
        idx=lambda p:{str(f.relative_to(p)):build.sha(f) for f in p.rglob('*') if f.is_file()}
        assert_eq(idx(d),idx(dest),'deterministic build')
    src=build.REPO/'THERMAL-G3_actual_host/execution/thermal_g3_q1/results/decks/FULL_NOM.cir'
    assert_eq(build.sha(src),'c4ac0210d8a4204052563103c3cb9d3349b52a5f8c765bc616f162e047027f87','FULL_NOM')
    old={l.split()[0]:l.split()[1:] for l in src.read_text().splitlines() if l.strip()}
    obs=readcsv(d/'observations.csv')
    all_signals=[o['candidate_raw_name'] for o in obs]
    assert_eq(len(set(all_signals)),1271,'unique observation set')
    assert_eq(len(all_signals),1271,'column count')
    gates=defaultdict(set)
    defs={}
    nodes=Counter()
    par=Counter()
    geom=[]
    for i,line in enumerate((d/'F2.inc').read_text().splitlines(),1):
        name,*t=line.split()
        if name in defs or name[0] not in 'nrcbv':
            raise ValueError((i,name))
        defs[name]=t
        if name[0]=='n':
            assert_eq(len(t),7,name)
            gates[t[1]].add(name)
            nodes.update(t[:4])
            if not (8e-7<=float(t[5][2:])<=1.e-5 and 5e-7<=float(t[6][2:])<=1.e-5):
                geom.append(name)
        else:
            nodes.update(t[:2])
            if name.startswith('cpar_'):
                par[t[0]]+=1
                assert_eq(t[1:],['0','5e-14'],name)
    assert_eq(len(geom),8,'archived cbuf1 lengths')
    for n in geom:
        if '_cbuf1_' not in n:raise ValueError(n)
    for k in '123':
        nodes['s'+k+'_te']+=1
        assert_eq(defs['nhsw'+k+'_sw'][1],'gw'+k+'_col_qb','source gate')
        assert_eq(defs['nspwi'+k+'_bias'][1],'gw'+k+'_op_aqb','injection gate')
        assert_eq(defs['rhsw'+k+'_r2'],['hsw'+k+'_h1','hw'+k,'1e+06'],'history exchange')
        assert_eq(defs['chsw'+k+'_c2'],['hw'+k,'0','4.7e-07'],'storage')
        for j in range(1,11):
            assert_eq(defs[f'ngw{k}_e{j}_ip'][1],f's{k}_ya','aligned station +')
            assert_eq(defs[f'ngw{k}_e{j}_in'][1],f's{k}_zb','aligned station -')
    assert_eq(gates['hw2'],{'nthw12r_st_mh','nthw23f_st_mh'},'shared storage')
    assert_eq({n for n in gates['gw2_op_aq'] if n.startswith('nth')},{'nthw12f_st_mp','nthw23r_st_mp'},'common reader')
    for row in readcsv(d/'ports.csv'):
        r=row['arm']
        sign=r[-1]
        a,b=r[:2] if sign=='f' else r[1::-1]
        edge=r[:2]
        other=edge+('r' if sign=='f' else 'f')
        assert_eq(row['origin']+row['destination'],''.join('BAC'[int(k)-1] for k in a+b),'address')
        assert_eq(defs['rspwrs'+edge],['spw'+edge[0],'spws'+edge,'200000'],'sense')
        assert_eq(defs['rspwrt'+edge],['spws'+edge,'spw'+edge[1],'800000'],'coupling')
        hi,lo=['spw'+edge[0],'spws'+edge][::1 if sign=='f' else -1]
        for n,v,key in [
             ('nsgw'+r+'_ota_m1',hi,'sigma_high'),('nsgw'+r+'_ota_m2',lo,'sigma_low'),
             ('nthw'+r+'_st_mh','hw'+a,'theta_storage'),('nthw'+r+'_st_mp','gw'+b+'_op_aq','theta_arrival'),
             ('ncdw'+r+'_hsf_sw','sgw'+r+'_op_aqb','match_low'),
             ('ncdw'+r+'_hcf_sw','sgw'+other+'_op_aqb','conflict_low'),
             ('ncdw'+r+'_st_mp','thw'+r+'_op_aq','cdir_read'),
             ('ncdw'+r+'_kp','thw'+r+'_op_aq','cdir_read'),('nagw'+r+'_bias','cdw'+r+'_op_aqb','output_hold_low')]:
            assert_eq((defs[n][1],row[key]),(v,v),n)
            if n.startswith(('nth','ncd')):assert_eq(old[n][1],v,'FULL_NOM gate '+n)
        assert_eq(defs['ncdw'+r+'_kh'][1],'cdw'+r+'_hcg','buffered conflict')
        assert_eq(old['ncdw'+r+'_kh'][1],'cdw'+r+'_hc','old conflict')
        assert_eq(defs['nagw'+r+'_cp'][0],'load_'+('pos' if sign=='f' else 'neg'),'output rail')
    for rail in ('pos','neg'):
        assert_eq(defs['rld'+rail],['load_'+rail,'vmid','100000'],'load R')
        assert_eq(defs['cld'+rail],['load_'+rail,'vmid','1e-06'],'load C')
    # No extra electrical station, duplicate parasitic, cross-boundary typo or open terminal.
    assert_eq({n for n in nodes if nodes[n]<2},set(),'degree')
    for n in set(nodes)-{'0','vsrc'}:
        assert_eq(par[n],0 if re.fullmatch(r's[123]_t(ea?|h|n|p)',n) else 1,n)
    columns=set(all_signals)
    assert_eq({e for e in columns if e.startswith('v(')},{'v('+n+')' for n in nodes if n!='0'},'all nodes')
    for e in columns:
        if e.startswith('i(@'):
            assert_eq(e[3:-5] in defs,True,'missing channel')
    for case in CASES:
        pattern={'01_transit':(10.6,13.6,16.6),'02_common':(13.6,13.6,13.6),'03_local':(13.6,10.6,None)}[case]
        ambient=(d/case/'ambient.inc').read_text().splitlines()
        assert_eq(len(ambient),3,'inputs')
        for k,line in enumerate(ambient,1):
            t=pattern[k-1] or 13.6
            amplitude=0 if pattern[k-1] is None else 3
            expect=f'bs{k}_te s{k}_te 0 V=(18.5+{amplitude}*(1/(1+exp(-(time-{t})/0.05))-1/(1+exp(-(time-{t+7})/0.05))))'
            assert_eq(line,expect,'physical input')
        proto=(d/case/'BENCH.cir').read_text().splitlines()
        i=proto.index('delete all')
        saves=[l[5:] for l in proto[i:] if l.startswith('save ')]
        assert_eq(saves,[k[2:-1] if k.startswith('i(@') else k for k in all_signals[1:]],'tran save switch')
        assert_eq([l[5:] for l in proto[:i] if l.startswith('save @')],[k for k in saves if k.startswith('@')],'OP Id')
        assert_eq(proto.count('run accepted.raw'),1,'single tran')
        assert_eq(proto.count('op'),1,'single cold op')
        assert_eq(proto[4:6],['.options klu method=gear reltol=1e-5 abstol=1e-16 trtol=0.1','.tran 0.001 40.7 0 0.000125'],'179 contract')
    assert_eq(len(set(keys())),6300,'COS unique')
    assert_eq([k for k in keys() if 'vestibular-' in k],[],'foreign keys')
    f1=build.BASE.parent/'thermal-f1-prep/deck'
    for name in ['F2.inc','observations.csv','fanout.csv','ports.csv']:
        assert_eq(build.sha(d/name),build.sha(f1/name.replace('F2.inc','F1.inc')),name)
    assert_eq(build.sha(d/'F2_ALL_KEYS.txt'),'fd59797f813e91e56563f5c1d3e99344a54c3a759e3c556410c98c0f26223cdd','approved pre-sign list')
    return dict(cards=len(defs)+3,verified_station_addresses=3,checked_arms=4,unmatched_nodes=0,
                nmos_pmos=sum(n.startswith('n') for n in defs),outside_nominal_geometry=geom,
                driven_station_Ks=21,local_C_Ks=0,output_drivers=4,load_pairs=1,keys=len(keys()),
                all_node_observations=len(nodes)-1,shared_supply='vsrc/vdd/vmid/vrest/0',parasitics=sum(par.values()))

if __name__=='__main__':
    print(json.dumps(verify(build.BASE/'deck'),indent=2))
