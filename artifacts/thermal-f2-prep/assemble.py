"""F2 warm B--A--C. Exact row provenance from the Run179 full arm. No simulator."""
from pathlib import Path
import argparse, csv, ctypes, hashlib, json, math, re, sys
from collections import Counter, defaultdict

BASE = Path(__file__).resolve().parent
REPO = BASE.parents[1]
sys.path.insert(0,str(BASE/'runtime'))
from plan import CASES, TARGETS, ON, ARMS, SITES, END, FIRST, WARM_REST, TAIL
from plan import PREFIX, SLOTS, PARTS, LIMIT, INDEX_BUDGET, keys

def check(ok, label):
    if not ok:
        raise ValueError(label)

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def dump(path, obj):
    path.write_text(json.dumps(obj, sort_keys=True, indent=2, ensure_ascii=False, allow_nan=False)+'\n')

def table(path, header, rows):
    with path.open('w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(header.split())
        w.writerows(rows)

def origin():
    src=BASE/'source'
    c=json.loads((src/'CONTRACT.json').read_bytes())
    check(sha(src/'CONTRACT.json')=='c768e0d1d10fd1e5b7edce64188b1426ee9dd487d2201509cbd7d1b387ddb229','179 contract')
    check(sha(src/'bench.cir')==c['deck_sha256']=='5d026bc81e4dcc17c34e7f51f6ef3f94129ec0161812ac131644551359c1a010','179 deck')
    check(sha(src/'FINAL.json')=='c4f7a8dbd3b5507c99b7eaf41a64df53f833b8f5b17642574929e52c62704ec3','179 result')
    return ['']+(src/'bench.cir').read_text().splitlines(),c

def rename_site(s,k):
    s=re.sub(r'^v(q[eh]s)1 ',lambda m:'v'+m[1]+k+' ',s)
    return s.replace('gw1_',f'gw{k}_').replace('hsw1_',f'hsw{k}_').replace('hw1',f'hw{k}').replace('s1_',f's{k}_')


def move_edge(s,edge):
    # Transform addresses only. Never change sizes, values, receptor/bias indices or suffixes.
    s=s.replace('full_','').replace('sense_plus','spw1').replace('sense_minus','spws12')
    if edge=='12':
        return s
    check(edge=='23',edge)
    s=re.sub(r'(gw|hw|spw)([12])(?=_|\s|$)',lambda m:m[1]+str(int(m[2])+1),s)
    return re.sub(r'(sgw|thw|cdw|agw|spws|spwrs|spwrt|spwcs)12(?=[fr]|\s|$)',r'\g<1>23',s)

def circuit(a):
    rows=[]
    def add(i,group,text=None):
        rows.append((i,group,text or a[i]))
    for i in range(226,259):
        add(i,'supply')
    for k in SITES:
        for i in [*range(260,288),*range(375,900),*range(1425,1431)]:
            s=rename_site(a[i],k)
            if k=='2':
                j=i+(29 if i<375 else 525 if i<900 else 6)
                check(s==a[j],('station copies',i,j))
            if k=='3' and i<375:
                check(s==a[i+58],('front 3',i))
            add(i,'site'+k,s)
        for i in range(7,16):
            s=re.sub(r'(spwc|spwl|spwi|spw|gw)1',lambda m:m[1]+k,a[i])
            if k=='2':check(s==a[i+9],'sigma injector')
            add(i,'site'+k,s)
    for i in range(1537,2053):
        n=a[i].split()[1]
        if n.startswith(('thw','s4_')):continue
        add(i,'cpar')
        if n.startswith(('gw1_','hsw1_')) or n=='hw1':
            add(i,'cpar',rename_site(a[i],'3'))
    for i in range(157,224):
        n=a[i].split()[1]
        if n.startswith(('spwi','spw')) and n not in ('spw4','spws34') and not n.startswith('spwi4_'):
            add(i,'cpar')
    for edge in ('12','23'):
        for i in [43,44,2054,*range(51,157),*range(1437,1537),*range(2055,2191),
                  *range(2193,2200),*range(2202,2209),*range(2209,2279)]:
            add(i,'edge'+edge,move_edge(a[i],edge))
        for i in [*range(157,224),*range(1537,2053)]:
            if a[i].split()[1].startswith(('sgw12','thw12')):
                add(i,'cpar',move_edge(a[i],edge))
    for i in (2191,2192,2200,2201,2279,2280):
        add(i,'loads',move_edge(a[i],'12'))
    return rows

def drives(a,case):
    # Time translations of the same ambient card. Only the local control
    # sets the C amplitude to zero. The receptor, bias and real loads remain.
    for k,on in zip(SITES,ON[case]):
        source=288 if on==10.6 else 259
        text=a[source].replace('s2_' if source==288 else 's1_', 's'+k+'_')
        if on is None:
            text=text.replace('18.5+3*','18.5+0*')
        elif source==259:
            text=text.replace('time-13.6',f'time-{on:.1f}').replace('time-20.6',f'time-{on+7:.1f}')
        yield source,'ambient',text

def selected(name):
    if name.startswith(('ncdw','nthw','nsgw')):
        return name.endswith(('_sh1','_sh2','_dis','_porm','_st_mh','_st_mp','_rm_md','_rm_mo',
          '_ota_m1','_ota_m2','_ota_m3','_ota_m4','_kh','_kp','_cbuf1_n','_cbuf1_p',
          '_hsf_sw','_hcf_sw','_op_tsw','_km1','_km2'))
    if name.startswith(('nspwi','nagw')):
        return True
    return bool(re.match(r'n(hsw[123]_sw|gw[123]_(col_(sh1|sh2|dis|porm)|op_tsw|cin_cp)|s[123]_(am1|am2|ta|tb))$',name))

def incidence(rows,out):
    pins=defaultdict(list)
    ids={}
    sources=[]
    cards={}
    links=[]
    for i,g,s in rows:
        t=s.split()
        name=t[0]
        check(name not in cards,('duplicate',name))
        cards[name]=t
        terms=t[1:5] if name.startswith('n') else t[1:3]
        for j,n in enumerate(terms):
            pins[n].append((name,j))
        if name.startswith('v'):sources.append(name)
        if name.startswith('n'):
            check(t[5] in ('pch','nch') and t[4]==('vsrc' if t[5]=='pch' else '0'),name)
            if selected(name):
                ids[name]=terms
        links.append((name,g,i,' '.join(terms),' '.join(t[len(terms)+1:])))
    table(out/'incidence.csv','device region run179_line terminals parameters_01_transit',links)
    volts=sorted(set(pins)-{'0'})
    obs=[('time','s','native')]+[(f'v({n})','V','node') for n in volts]
    obs+=[('i(@'+name+'[id])','A',' '.join(ids[name])) for name in sorted(ids)]
    obs+=[('i('+n+')','A','source') for n in sorted(sources)]
    table(out/'observations.csv','candidate_raw_name unit node_or_DGSB',obs)
    fan=[]
    for n in volts:
        if not re.fullmatch(r'(gw[123]_(op_aqb?|col_qb)|hw[123]|(cdw|sgw|thw)\d\d[fr]_op_(p|aqb?)|spw[123]|spws\d\d)',n):
            continue
        gates=[name for name,j in pins[n] if j==1 and name.startswith('n')]
        area=sum(float(cards[x][6][2:])*float(cards[x][7][2:])*1e12 for x in gates)
        capacitance=sum(float(cards[x][3]) for x,j in pins[n] if x.startswith('c'))
        fan.append([n,len(gates),round(area,6),capacitance,' '.join(gates)])
    table(out/'fanout.csv','node gates nominal_WL_um2 explicit_cap_F including_local_gates',fan)
    return obs,len(ids),len(sources),dict(Counter(n[0] for n in cards))

def write_bench(out,c,obs,case):
    signals=[k[2:-1] if k.startswith('i(@') else k for k,u,_ in obs[1:]]
    commands=['* F2 warm B-A-C '+case,'.include "c05_ekv26_typ.lib"',
              '.include "F2.inc"','.include "ambient.inc"',c['solver_options'],'.'+c['analysis'],'.control',
              'pre_osdi ./ekv26_linux.osdi','set num_threads=1','set filetype=binary',
              'echo TG3_READY_OP_ATTEMPTED','save all']
    commands+=['save '+s for s in signals if s.startswith('@')]
    commands+=['op','write READY_OP.raw all','let op_verified = 0','shell python3 -B op_check.py',
               'source approved.cmd','delete all']
    commands+=['save '+s for s in signals]
    commands+=['if op_verified','echo TG3_OP_VERIFIED','echo TG3_READY_TRANSIENT_STARTED',
               'run accepted.raw','rusage all','end','quit','.endc','.end']
    (out/'BENCH.cir').write_text('\n'.join(commands)+'\n')

def geometry(nv):
    bd=ctypes.CDLL('libzstd.so.1').ZSTD_compressBound
    bd.argtypes=[ctypes.c_size_t]
    bd.restype=ctypes.c_size_t
    # Reserve worst-case header, align rows to 32. The column offsets are global.
    rows=32*((LIMIT-INDEX_BUDGET)//(8*nv*32))
    while rows>0 and INDEX_BUDGET+4+nv*bd(8*rows)>LIMIT:
        rows-=32
    check(rows>0,'no block size')
    index=len(json.dumps(dict(first_row=99_999_999,rows=rows,columns=[[99_999_999_999,bd(rows*8)]]*nv,
              raw_payload_sha256='0'*64,roundtrip_sha256='0'*64),separators=(',',':')))
    check(index<=INDEX_BUDGET and SLOTS*LIMIT<10**11 and rows*SLOTS<10**8,'index geometry')
    return dict(columns=nv,rows=rows,stride=8*nv,index_bound=index,block_bound=INDEX_BUDGET+4+nv*bd(8*rows),
                data_slots=SLOTS,metadata_slots=PARTS,keys=len(keys()),initial_row_capacity=rows*SLOTS,
                scenarios=[dict(points=n,raw_payload_bytes=nv*8*n,blocks=math.ceil(n/rows))
                           for n in (822783,1_000_000,1_500_000,2_000_000)])

def build(out):
    a,c=origin()
    out.mkdir(parents=True,exist_ok=False)
    cards=circuit(a)
    (out/'F2.inc').write_text('\n'.join(s for _,_,s in cards)+'\n')
    obs,nid,ns,counts=incidence(cards+list(drives(a,CASES[0])),out)
    profiles=[]
    for case in CASES:
        d=out/case
        d.mkdir()
        (d/'ambient.inc').write_text('\n'.join(s for _,_,s in drives(a,case))+'\n')
        write_bench(d,c,obs,case)
        for k,(i,_,s) in zip(SITES,drives(a,case)):
            start=ON[case][int(k)-1]
            delta=0 if start is None else 3
            profiles.append([case,k,'BAC'[int(k)-1],i,start,None if start is None else start+7,delta,0.05,7*delta])
    table(out/'inputs.csv','case station address run179_line on_s off_s delta_K edge_s integral_delta_K_s',profiles)
    table(out/'ports.csv','arm origin destination theta_storage theta_arrival sigma_high sigma_low match_low conflict_low cdir_read output_enter output_hold output_hold_low driver shared_load',
        [(r,*(['BAC'[int(k)-1] for k in (r[:2] if r[2]=='f' else r[1::-1])]),
          'hw'+r[0 if r[2]=='f' else 1],'gw'+r[1 if r[2]=='f' else 0]+'_op_aq',
          *(['spw'+r[0],'spws'+r[:2]][::(1 if r[2]=='f' else -1)]),
          'sgw'+r+'_op_aqb','sgw'+r[:2]+('r' if r[2]=='f' else 'f')+'_op_aqb','thw'+r+'_op_aq',
          'cdw'+r+'_op_p','cdw'+r+'_op_aq','cdw'+r+'_op_aqb','nagw'+r+'_cp','load_'+('pos' if r[2]=='f' else 'neg')) for r in ARMS])
    dump(out/'BUDGET.json',dict(**geometry(len(obs)),id=nid,source_I=ns,voltage=len(obs)-nid-ns-1,devices=counts))
    dump(out/'CONTRACT.json',dict(base_ordinal=FIRST-1,scope='F2_THERMAL',cases=CASES,prefix=PREFIX,
         targets=TARGETS,onsets_BAC=ON,rest=WARM_REST,tail=TAIL,end_s=END,thresholds=c['thresholds'],
         op='unpowered',ramp_s=.02,load_F=c['rail_F'],load_ohm=c['rail_ohm'],authorization_in_deck=False))
    (out/'F2_ALL_KEYS.txt').write_text('\n'.join(keys())+'\n')

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('destination',type=Path,help='new directory')
    build(ap.parse_args().destination)
