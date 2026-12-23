"""C-1. From original workspace run with python -B in a NEW output directory.
No simulator, native integration or test-suite calls. Copies only derived decks and inputs."""
import csv, json, hashlib, difflib, sys, re, shutil
from pathlib import Path
import numpy as np
from scipy.spatial.transform import Rotation
from scipy.linalg import expm
from scipy.integrate import cumulative_trapezoid
W=Path('/workspace')
O=W/'output'
R=W/'TheLiying-cloudtest'
sys.path.insert(0,str(R))
from reconstruction.verify import hierarchy
from reconstruction.bilateral import project,stone_sources,SPATIAL
from reconstruction.joint_zx import aggregate
C=Path(__file__).resolve().parent
D=O/'G0_Z_SIGMA_DRAFT'
A=O/'VESTIBULAR_AB'
F=O/'fork_triad_20261214'
B=F/'build/fork'
P=O/'thermal-g3-spatial-pair-run227-20261210'
J=O/'joint_zx'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def digest(s):return hashlib.sha256(s.encode()).hexdigest()
def table(name,head,rows):
    with (C/name).open('w',encoding='utf-8-sig',newline='') as h:
        f=csv.writer(h); f.writerow(head.split()); f.writerows(rows)
def write(name,s): (C/name).write_text(s)
def js(name,x):write(name,json.dumps(x,ensure_ascii=False,indent=2)+'\n')
def sub(t,n):
    i=t.index('.subckt '+n+' ')
    return t[i:t.index('.ends '+n,i)+len('.ends '+n)]
def difference(old,new,a,b):
    write(a+'__'+b+'.diff',''.join(difflib.unified_diff((old+'\n').splitlines(True),(new+'\n').splitlines(True),a,b)))
sources={}
def track(p):
    ident=str(p.relative_to(W))
    assert sources.setdefault(ident,sha(p))==sha(p)
    return p
ab=list(csv.reader(track(A/'SHA256.csv').read_text(encoding='utf-8-sig').splitlines()))[1:]
def audit():
    for k,path,h in ab:
        if k not in 'D DS DG DB DI DL J JG JF JT JB MZ XP TP XY CSV LIB OSDI ASM BIL MP H179 H296 H302 H303 CH EV'.split():continue
        path,_,scope=path.partition('#')
        p=track(W/path)
        assert (digest(sub(p.read_text(),scope)) if scope else sha(p))==h,k
    assert sha(track(A/'SPEC.md'))=='cd11b460338a1d7221dca6830e97267e7e9114b886f10bae07beb72dc87d7345'
audit()
track(R/'reconstruction/verify.py')
track(Path(SPATIAL.__file__).resolve())
d=(D/'Z_SIGMA_DRAFT.inc').read_text()
j=(J/'JOINT.inc').read_text()
x=track(B/'FORK_PAIR.inc').read_text()
assert sub(d,'g0_sensor')==sub(j,'g0_sensor') and sub(x,'fork_g0')==sub(j,'fork_g0')
assert sha(track(B/'c05_ekv26_typ.lib'))==sha(J/'c05_ekv26_typ.lib')
shutil.copyfile(J/'c05_ekv26_typ.lib',C/'c05_ekv26_typ.lib')
parents={'Z':sub(d,'g0_sensor')+'\n'+d[d.index('Xg_xy_xplus '):d.index('* External pulse')].strip(),
         'X':x[x.index('.subckt fork_g0 '):].strip()}
stations={'Z':['xy_xplus','xy_xminus'],'X':['r_fork_x_gyro','l_fork_x_gyro']}
mounts={'Z':json.loads((D/'MOUNTS_Z.json').read_text()),'X':json.loads(track(F/'MOUNTS.json').read_text())['table']}
js('addresses.json',mounts)
single=sub(d,'sigma_pair')
edge='rreverse_full_spwrt12 space_div space_minus 800000'
def reverse(line):
    tokens=line.replace('sgw12f','sgw12r').replace('sigma_','sigma_r_').split()
    return ' '.join({'space_plus':'space_div','space_div':'space_plus'}.get(t,t) for t in tokens)
receivers=[a for a in single.splitlines() if 'sgw12f' in a.split()[0]]
back='\n'.join(map(reverse,receivers))
assert len([a for a in receivers if a.startswith('n')])==36
dual=single.replace('sigma_pair','sigma_dual').replace('sigma_q sigma_p sigma_vm\n','sigma_q sigma_p sigma_vm sigma_r_q sigma_r_p sigma_r_vm\n').replace(edge,back+'\n'+edge)
assert dual.replace(back+'\n','').replace(' sigma_r_q sigma_r_p sigma_r_vm','').replace('sigma_dual','sigma_pair')==single
opened=dual.replace(edge+'\n','').replace('sigma_dual','sigma_dual_open')
assert opened.replace('sigma_dual_open','sigma_dual').splitlines()==[a for a in dual.splitlines() if a!=edge]
difference(single,dual,'sigma_pair','sigma_dual')
difference(dual,opened,'sigma_dual','sigma_dual_open')
core=sub(j,'theta_core')
mh='nreverse_full_pn_st_mh reverse_full_pn_mi h2 reverse_full_pn_st_x 0 nch W=2e-06 L=4e-06'
fake='nread_dummy 0 h2 0 0 nch W=2e-06 L=4e-06'
assert core.count(mh)==1
cut=core.replace('theta_core','theta_isolated').replace(mh,mh.replace(' h2 ',' 0 ')+'\n'+fake)
difference(core,cut,'theta_core','theta_isolated')
def assemble(fam,kind):
    r,l=stations[fam]
    lines=['* C-1 offline, bind model and one matching six-channel input externally',parents[fam]]
    if kind=='SIGMA':
        lines.extend([sub(d,'isolated_bias'),dual,opened,sub(d,'pulse_inv'),sub(d,'load_driver')])
        for a in ('full','open','restored'):
            cell='sigma_dual_open' if a=='open' else 'sigma_dual'
            lines.extend([f'Xbias_{a} src_{a} rail_{a} rest_{a} thr_{a} mid_{a} por_{a} iref_{a} isolated_bias',
             f'Xs_{a} rail_{a} src_{a} rest_{a} thr_{a} mid_{a} por_{a} iref_{a} {r}_aqb {l}_aqb plus_{a} minus_{a} div_{a} q_f_{a} p_f_{a} vm_f_{a} q_r_{a} p_r_{a} vm_r_{a} {cell}'])
            for direction in 'fr':
                u=direction+'_'+a
                lines.extend([f'Xinv_{u} p_{u} pb_{u} rail_{a} src_{a} pulse_inv',
                              f'Xload_{u} pb_{u} rail_{a} src_{a} mid_{a} iref_{a} load_{u} load_driver'])
    else:
        lines.extend([sub(j,'isolated_bias'),core,cut])
        for direction,first,last in [('f',r,l),('r',l,r)]:
            for arm in ('ab','aonly','bonly','neither','cut','restored'):
                a=direction+'_'+arm
                cell='theta_isolated' if arm=='cut' else 'theta_core'
                g=first+'_aqb'; b=last+'_p'
                lines.append(f'Xbias_{a} src_{a} rail_{a} rest_{a} thr_{a} mid_{a} por_{a} iref_{a} irefp_{a} isolated_bias')
                if arm in ('bonly','neither'):
                    lines.append(f'ndummy_a_{a} rail_{a} {g} rail_{a} src_{a} pch W=4e-06 L=5e-07')
                    g='rail_'+a
                if arm in ('aonly','neither'):
                    lines.append(f'ndummy_b_{a} 0 {b} 0 0 nch W=4e-06 L=1e-06')
                    b='0'
                lines.append(f'Xtheta_{a} {g} {b} rail_{a} h1_{a} h2_{a} tm_{a} trip_{a} tq_{a} load_{a} mid_{a} rest_{a} src_{a} thr_{a} por_{a} iref_{a} {cell}')
    return '\n'.join(lines)+'\n'


from collections import Counter,defaultdict
trace=[]; cells=[]; stats={}; supplies=[]; pins=[]; fans=[]; m11=[]; paths=[]; binds=[]
def inspect(fam,kind):
    tag=fam+'_'+kind
    body=assemble(fam,kind)
    write(tag+'.inc',body)
    top,mos,aliases,inst=hierarchy(body.splitlines())
    is_s=kind=='SIGMA'
    lines={}; obs=[]; nodes=set(); attached=defaultdict(set)
    def scope(k):return sub(body,k).splitlines()[1:-1]
    for k in sorted(set(i['cell'] for i in inst.values())):
        cells.append([tag,k,digest(sub(body,k)),sum(i['cell']==k for i in inst.values()),sub(body,k).splitlines()[0]])
    for name,i in inst.items():
        pins.extend([tag,name,i['cell'],n,p,v] for n,(p,v) in enumerate(i['ports'].items(),1))
        for card in scope(i['cell']):
            toks=card.lower().split()
            if toks and not toks[0].startswith('*'): lines[name+'.'+toks[0]]=toks[1:]
    lines.update((k,v) for k,v in top.items() if not k.startswith('x'))
    for k,v in lines.items():
        root,_,key=k.rpartition('.')
        def net(a):
            p=root+'.'+a if root and a!='0' else a
            return aliases.get(p,p)
        nc={'n':4,'r':2,'c':2,'v':2,'b':2}[key[0]]
        ns=list(map(net,v[:nc]))
        nodes.update(ns)
        for q in ns:attached[q].add(k)
        if key.startswith('n'): assert ns==mos[k]
        lines[k]=ns+v[nc:]
    assert all(len(connected)>1 or node.endswith(('_input','_demod','.reverse_yaw_vzero','_cap_plus','_cap_minus')) for node,connected in attached.items()),[(n,x) for n,x in attached.items() if len(x)==1][:10]
    nodes.update(key+('_input' if fam=='Z' else '_gyro_demod') for key in mounts[fam])
    for k,v in lines.items():
        root,_,key=k.rpartition('.')
        if key.startswith('b'):
            for q in re.findall(r'v\(([^)]+)\)',' '.join(v[2:])):
                for ref in q.split(','):
                    assert (aliases.get(root+'.'+ref,root+'.'+ref) if root and ref!='0' else ref) in nodes,ref
    for k,v in lines.items():
        owner,_,dev=k.rpartition('.')
        if owner and dev.startswith('b'):
            def resolve_expr(match):
                return 'v('+','.join(aliases.get(owner+'.'+p,owner+'.'+p) if p!='0' else p for p in match.group(1).split(','))+')'
            v[2:]=[re.sub(r'v\(([^)]+)\)',resolve_expr,tok) for tok in v[2:]]
    table(tag+'_cards.csv','instance expanded_nodes_then_parameters',[(k,' '.join(v)) for k,v in sorted(lines.items())])
    st=stations[fam]
    assert len(set(mounts[fam]))==6
    for key,m in mounts[fam].items():
        i='rl'.index(m['side']); s=st[i]
        offset=np.array(m['position_m'])-m['center_m']
        assert abs(np.linalg.norm(offset)-.003)<1e-12
        sig=key+('_hist' if fam=='Z' else '_gyro_port')
        bus=s+('_hist' if fam=='Z' else '_port')
        for q,val in [(bus,10000),(sig+'_drive',200),(s+'_zero',2e6)]:
            assert sum(1 for k,v in lines.items() if k.startswith('r') and set(v[:2])=={sig,q} and float(v[2])==val)==1,(sig,q)
        paths.append([tag,key,m['position_m'],offset.tolist(),m['sensitive'],key+('_input' if fam=='Z' else '_gyro_demod'),sig,bus,'xg_'+s,s+'_aqb',s+'_p'])
    for s in st:
        for suff,n in [('aqb',9 if is_s else 6),('p',0 if is_s else 6)]:
            net=s+'_'+suff
            loads=[k for k,v in mos.items() if v[1]==net and not k.startswith('xg_')]
            assert len(loads)==n,(tag,net,loads)
            for k in loads:
                fans.append([tag,net,k,*lines[k],'dummy' if 'dummy' in k else 'real'])
                if not is_s:assert lines[k][4:]==('pch w=4e-06 l=5e-07' if suff=='aqb' else 'nch w=4e-06 l=1e-06').split()
    ids=set()
    for k in mos:
        if re.search(r'(_cp|_ota_m[1234t]|_st_m[hpx]|_rm_m[do]|_hp_sw|_dummy|_kporclamp|_dis|_sh1|_porm|_rst)$',k) or k.startswith('ndummy_'):
            if not k.startswith('xg_'):ids.add(k)
    volt={q for q in nodes if not q.startswith('xg_') or re.search(r'(_q|_vm|_aqb?|_p|_at|_ad|_ok|_x_m|_x_da|_x_db|_irefp?_n|_hold|_por|_h)$',q)}
    for k in ids:volt.update(mos[k])
    obs=[['time','s','native'],*[['v('+q+')','V','node'] for q in sorted(volt-{'0'})]]
    for k in sorted(ids):
        obs.append(['i(@'+('n.' if '.' in k else '')+k+'[id])','A',' '.join(mos[k])])
    rails=set(); refs=set()
    for k,v in lines.items():
        if not k.endswith('.vreverse_src'): continue
        pref=k.split('.')[0]; src=v[0];rail=lines[pref+'.rreverse_int'][1]
        assert v[1:]==['0','dc','3.0'] and lines[pref+'.rreverse_int']==[src,rail,'1'] and lines[pref+'.creverse_dec']==[rail,'0','1e-05']
        ref=lines[pref+'.rreverse_iref'][1]
        assert lines[pref+'.rreverse_iref']==[rail,ref,'2.2e+06']
        assert mos[pref+'.nreverse_irefd']==[ref,ref,'0','0']
        assert rail not in rails and ref not in refs
        rails.add(rail);refs.add(ref)
        own=inst[pref]['ports']
        fields=['reverse_vrest','reverse_vthr','reverse_vmid','reverse_por_hold','reverse_sensor_zero'] if pref.startswith('xg_') else ['rest','vthr','mid','por','zero']
        supplies.append([tag,pref,src,rail,ref,lines[pref+'.nreverse_irefm'][0] if pref+'.nreverse_irefm' in lines else '-',*[own.get(p,'-') for p in fields],'0',sum(v[1]==ref for v in mos.values())])
        obs.append(['i(v.'+k+')','A','source + to 0'])
    assert len(rails)==(5 if is_s else 14)
    # Check body ties and that arm-to-arm sharing stops at G0 and ground.
    groups=defaultdict(set)
    for k,v in lines.items():
        owner,_,dev=k.rpartition('.')
        if owner.startswith('xg_') or not owner and not k.startswith('ndummy_'):continue
        arm=owner.split('_',1)[1] if owner else k.split('_',2)[-1]
        if owner.startswith(('xinv_','xload_')):arm=arm[2:]
        bp=inst['xbias_'+arm]['ports']
        for pos,q in enumerate(v[:4 if dev.startswith('n') else 2]):
            if q=='0':continue
            if q in [s+'_'+p for s in st for p in ['p','aqb']]:
                assert pos==1 and k in mos
            else:groups[q].add(arm)
    assert all(len(arms)==1 for arms in groups.values())
    for k,(dr,gate,source,bodypin) in mos.items():
        owner=k.split('.')[0]
        if k.startswith('ndummy_'):
            src='src_'+k.split('_',2)[-1]
            assert dr==source==('rail_'+k.split('_',2)[-1] if k.startswith('ndummy_a') else '0')
        else:
            ports=inst[owner]['ports']
            src=ports.get('vsrc',ports.get('reverse_vsrc'))
        assert bodypin==('0' if lines[k][4]=='nch' else src)
    for owner in inst:
        if owner.startswith(('xbias_','xg_')):
            assert lines[owner+'.vreverse_yaw_vzero']==[owner+'.reverse_yaw_vzero','0','dc','1.9']
    assert len([k for k in lines if k.split('.')[-1][0]=='v'])==len(rails)*2
    stats[tag]=dict(primitives=Counter(k.split('.')[-1][0] for k in lines))
    for name,i in inst.items():
        if not name.startswith(('xs_','xtheta_','xload_','xinv_')):continue
        ports=i['ports']; arm=name.split('_',1)[1]
        if name.startswith(('xload_','xinv_')):arm=arm[2:]
        bp=inst['xbias_'+arm]['ports']
        assert all(ports[key]==bp[key] for key in set(ports)&set(bp))
        if name.startswith(('xload_','xinv_')):continue
        for direction in ('fr' if is_s else arm[0]):
            f=direction=='f'
            first,second=st if f else st[::-1]
            u=direction+'_'+arm if is_s else arm
            suffix=arm if is_s else arm[2:]
            p=name+'.nreverse_full_'
            if is_s:
                assert ports['xplus_aqb']==st[0]+'_aqb' and ports['xminus_aqb']==st[1]+'_aqb'
                a,b=(first+'_aqb',second+'_aqb')
                g=('plus_'+arm,'div_'+arm) if f else ('div_'+arm,'plus_'+arm)
                for n,q in enumerate(g,1):
                    obj=p+'sgw12'+direction+'_ota_m'+str(n)
                    assert mos[obj][1]==q and lines[obj][-2:]==['w=1e-05','l=2e-06']
                assert lines[name+'.rreverse_full_spwrs12']==['plus_'+arm,'div_'+arm,'200000']
                assert lines.get(name+'.rreverse_full_spwrt12')==(None if arm=='open' else ['div_'+arm,'minus_'+arm,'800000'])
                assert inst['xinv_'+u]['ports']['pin']=='p_'+u and inst['xinv_'+u]['ports']['pout']==inst['xload_'+u]['ports']['trigger']=='pb_'+u
                driver='xload_'+u
                route='R→plus / L→minus, '+'→'.join(g)+', 200k; '+('open' if arm=='open' else '800k')+'; 5nF/1M per end'
                merge='div_'+arm
                output='vm_'+u+' → q_'+u+' → p_'+u+' → pb_'+u
                retained='站占用差方向，分站引脚可见'
                lost='单元身份与幅值，差值不辨共占和双静'
                test='断800k / 复接 / 独立镜像'
            else:
                a,b=ports['a'],ports['b']
                assert a==('rail_'+arm if suffix in ('bonly','neither') else first+'_aqb')
                assert b==('0' if suffix in ('aonly','neither') else second+'_p')
                mhid=p+'pn_st_mh'; sx=name+'.reverse_full_pn_st_x'
                assert mos[mhid]==[name+'.reverse_full_pn_mi','0' if suffix=='cut' else 'h2_'+arm,sx,'0']
                assert mos[p+'pn_st_mp']==[sx,b,'0','0']
                assert mos[p+'hp_sw'][1:]==[a,'rail_'+arm,'src_'+arm]
                if suffix=='cut':
                    assert mos[name+'.nread_dummy']==['0','h2_'+arm,'0','0']
                    m11.append([tag,arm,mhid,*mos[mhid],name+'.nread_dummy','0 h2_'+arm+' 0 0','v('+sx+')','i(@n.'+mhid+'[id])'])
                driver=name
                route='PMOS→100k→80nF→1M→37.6nF / 4.7M; '+('mh.G=0' if suffix=='cut' else 'h2→mh')+'; b→mp'
                merge=sx
                output='tm_'+u+' vs trip_'+u+' → tq_'+u
                retained='站序，先站保持与后站进入分开'
                lost='单元身份，保持内拍数，后站持续时长'
                test='单亲关断 / 假栅隔读 / 复接 / 反序'
            for card,value in [('rreverse_full_pn_load',100000),('creverse_full_pn_load',1e-7)]:
                q=lines[driver+'.'+card];assert q[:2]==['load_'+u,'mid_'+arm] and float(q[2])==value
            trace.append([tag,'d1',direction,suffix,name,first,second,a,b,route,merge,output,'load_'+u,'mid_'+arm,'rail_'+arm,'iref_'+arm,'0',test,retained,lost,sha(C/(tag+'.inc'))])
    assert len(mos)==sum(k.split('.')[-1][0]=='n' for k in lines)
    assert len(set(a[0] for a in obs))==len(obs)
    table(tag+'_observations.csv','candidate_raw_name unit node_or_DGSB',obs)
    by=Counter(k.split('.')[0] for k in mos)
    assert [by['xg_'+s] for s in st]==([765]*2 if fam=='Z' else [395]*2)
    if is_s:assert len(mos)==(1875 if fam=='Z' else 1135)
    stats[tag].update(cards=len(lines),MOS=len(mos),groups=dict(sorted(by.items())),rails=len(rails),columns=len(obs),Id=len(ids),V=len(volt-{'0'}))
for fam in 'ZX':
    for kind in ['SIGMA','THETA']: inspect(fam,kind)
js('counts.json',stats)
table('B2_P0_trace.csv','台架 代深 方向 臂 实例 优先或先站 对站 实接A或优先 实接B或对站 路径和阻容 汇聚 输出 负载 回中 供电 偏置 回流 干预 保留 丢失 装配SHA256',trace)
table('addresses.csv','bench key position_m offset_m sensitive input single bus G0 aqb p',paths)
table('cells.csv','bench cell definition_SHA256 count header',cells)
table('pins.csv','bench instance definition pin formal actual',pins)
table('fanout.csv','bench source MOS D G S B model W L type',fans)
table('supply.csv','bench instance vsrc rail iref_n irefp_n rest thr mid por zero return iref_n_gates',supplies)
table('M11.csv','bench arm mh D G S B dummy dummy_DGSB undershoot channel',m11)


w=dict(np.load(track(D/'reference/xy_WORLD_3D_STATES.npz')))
geo=json.loads(track(P/'MECHANICAL_PREFLIGHT.json').read_text())['geometry']
I=np.asarray(geo['inertia_kg_m2']); gravity=np.array(geo['gravity_world_m_s2'])
s=np.array([-1.,1.,1.]); S=np.diag(s)
assert np.allclose(S@np.diag(I)@S,np.diag(I)) and np.array_equal(s*gravity,gravity)
t=w['time_s'];assert len(t)==1501 and t[0]==0 and t[-1]==3.75 and np.all(np.diff(t)>0)
mirror={'time_s':t,'attitude_xyzw':w['attitude_xyzw']*np.r_[-s,1.]}
for k in 'force_world_N force_carrier_body_N position_m velocity_m_s specific_force_body_m_s2'.split():mirror[k]=w[k]*s
for k in 'torque_body_N_m omega_rad_s alpha_rad_s2'.split():mirror[k]=-w[k]*s
def maxabs(a):return float(np.max(np.abs(a)))
def orientation(m):return Rotation.from_quat(m['attitude_xyzw'])
def euler(m):
    om=m['omega_rad_s']
    return (m['torque_body_N_m']-np.cross(om,om*I))/I
def fb(m):return orientation(m).inv().apply(m['force_world_N'])/geo['body_mass_kg']
def accel(m):return m['force_world_N']/geo['body_mass_kg']+gravity
checks=dict(R=maxabs(orientation(mirror).as_matrix()-S@orientation(w).as_matrix()@S),
            euler_rad_s2=maxabs(euler(mirror)-mirror['alpha_rad_s2']),
            specific_m_s2=maxabs(fb(mirror)-mirror['specific_force_body_m_s2']),
            accel_m_s2=maxabs(accel(mirror)-accel(w)*s),
            initial=max(maxabs(mirror[k][0]-w[k][0]) for k in mirror))
assert max(checks.values())<1e-11,checks
checks['carrier_reference_deviation_m_s2']=maxabs(fb(mirror)-mirror['force_carrier_body_N']/geo['body_mass_kg'])
np.savez_compressed(C/'minus_xy_WORLD.npz',**mirror)
z=mounts['Z']
a=project(w,z);b=project(mirror,z)
opposite=lambda k:('l' if k[0]=='r' else 'r')+k[1:]
for k in z:assert maxabs(np.asarray(z[k]['position_m'])*s-z[opposite(k)]['position_m'])<1e-14
delta=np.column_stack([b[k]-a[opposite(k)] for k in z])
checks['max_pair_error_m_s2']=maxabs(delta)
def front(t,v):
    result=[]
    for side in 'rl':
        u=[v[side+'_stone_z_'+str(i)] for i in range(3)]
        result.extend([np.mean(u,axis=0),aggregate(t,u)[0]])
    return np.column_stack(result)
orig=front(t,a); ref=np.genfromtxt(D/'xy.csv',delimiter=',',skip_header=1)
checks['front_vs_xy_csv_V']=maxabs(orig[:,[1,3]]-ref[:,[5,10]])
est=front(t,b)
checks['reflected_front_error_V']=maxabs(est[:,[3,1]]-orig[:,[1,3]])
assert max(checks[k] for k in ['max_pair_error_m_s2','front_vs_xy_csv_V','reflected_front_error_V'])<1e-10
js('reflection.json',dict(geometry=geo,residuals=checks))
table('reflection.csv','time_s '+' '.join(b)+' '+' '.join('error_'+k for k in z)+' Rmean R_V Lmean L_V xy_Rmean xy_R_V xy_Lmean xy_L_V',np.column_stack([t,*b.values(),delta,est,orig]))
mask=(t>=3)&(t<=3.13)
table('first_peak.csv','time_s minus_R minus_R_V minus_L minus_L_V xy_R xy_R_V xy_L xy_L_V',np.column_stack([t,est,orig])[mask])
write('minus_xy.pwl.inc',stone_sources(t,b,z))
for n in ('xy','TplusZ'):shutil.copyfile(D/(n+'.pwl.inc'),C/(n+'.pwl.inc'))
def chunks(txt):
    return re.findall(r'(?ms)^V\S+ \S+ 0 PWL\(\n.*?^\+ \)$',txt)
for n in ('S','Rp','Rm'):
    inc=chunks(track(B/(n+'.cir')).read_text())
    assert len(inc)==6
    write(n+'.pwl.inc','\n'.join(inc)+'\n')
for n in ['xy','minus_xy','TplusZ','Rp','Rm','S']:
    path=C/(n+'.pwl.inc')
    family='Z' if n in ('xy','minus_xy','TplusZ') else 'X'
    expected={k+('_input' if family=='Z' else '_gyro_demod'):k for k in mounts[family]}
    cards=chunks(path.read_text())
    assert len(cards)==6
    for card in cards:
        addr=card.split()[1]
        k=expected.pop(addr)
        tp,vp=np.array(' '.join(s[1:] for s in card.splitlines()[1:-1]).split(),float).reshape(-1,2).T
        assert np.isfinite(vp).all() and (np.diff(tp)>0).all() and tp[0]==0 and tp[-1]==(3.75 if n in ['xy','minus_xy'] else 2.4)
        src='AB-1 TP'; err='';unit='m/s²'
        if family=='X':
            npz=track(F/f'{n}_{k}_128.npz')
            src=npz.name
            with np.load(npz) as data:
                assert data['code']==0 and not data['invalid'] and data['time_s'][-1]==tp[-1]
                err=maxabs(np.interp(data['time_s'],tp,vp)-data['values'][:,0])*5e5
                unit='uV at nominal 3V'
                assert err<=10,(k,err)
        elif n!='TplusZ':
            src='reflected' if n=='minus_xy' else 'original'
            assert maxabs(tp-t)<1e-13
            err=maxabs(vp-(b if n=='minus_xy' else a)[k])
            assert err<1e-12
        binds.append([family+'_SIGMA',n,k,addr,len(tp),tp[-1],src,err,unit,sha(path)])
    assert not expected
    write(f'{family}_SIGMA_{n}.cir',f'* C-1 offline input binding {n}, no analysis\n.include "c05_ekv26_typ.lib"\n.include "{family}_SIGMA.inc"\n.include "{path.name}"\n.end\n')
table('bindings.csv','bench input key node knots end_s reference max_error unit PWL_sha256',binds)


# Analytical single-axis force/torque candidates. No fork dynamics or G0 solve.
def integrate(v,t):return cumulative_trapezoid(v,t,axis=0,initial=0)
def candidate(fam,sign):
    tz=fam=='Z'
    t=np.arange(5001 if tz else 2401)*.001
    start,second,width=(3.,4.05,.15) if tz else (.2,1.05,.4)
    def pulse(onset):
        a=(t-onset)/width;inside=(a>0)&(a<1)
        return np.where(inside,np.sin(np.pi*a)**2,0),np.where(inside,np.sin(2*np.pi*a)*np.pi/width,0)
    A,dA=pulse(start);B2,dB=pulse(second)
    axis=np.eye(3)[int(tz)]
    if tz:
        alpha=sign*4*(B2-A)
        omega=integrate(alpha,t)
    else:
        omega=sign*.17*(A-B2)
        alpha=sign*.17*(dA-dB)
    angle=integrate(omega,t)
    rot=Rotation.from_rotvec(angle[:,None]*axis)
    Fz=(9.80665+.4*(A+B2))/np.cos(angle) if tz else np.full_like(t,9.80665)
    fw=Fz[:,None]*np.eye(3)[2]*geo['body_mass_kg']
    out=dict(time_s=t,attitude_xyzw=rot.as_quat(),force_world_N=fw,omega_rad_s=omega[:,None]*axis,
        alpha_rad_s2=alpha[:,None]*axis,torque_body_N_m=alpha[:,None]*axis*I)
    out['specific_force_body_m_s2']=fb(out)
    out['velocity_m_s']=integrate(accel(out),t)
    out['position_m']=integrate(out['velocity_m_s'],t)
    assert maxabs(euler(out)-out['alpha_rad_s2'])<1e-12
    local=project(out,mounts[fam])
    side,other=('r','l') if sign==1 else ('l','r')
    def key(s,i):return s+('_stone_z_' if tz else '_fork_x_')+str(i)
    pre=t<second;gap=(t>=start+width)&pre
    metric=dict(start_s=start,second_s=second,duration_s=width,quiet_s=round(second-start-width,6),
                peak_angle_rad=maxabs(angle),peak_torque_Nm=maxabs(out['torque_body_N_m']),
                end_position_m=out['position_m'][-1].tolist(),end_velocity_m_s=out['velocity_m_s'][-1].tolist(),
                end_angle_rad=float(angle[-1]),peak_Fz_N=maxabs(Fz))
    if tz:
        g=front(t,local);ii=1 if sign==1 else 3;jj=4-ii
        delay=g[:,jj];early=g[:,ii]
        metric.update(peak_A_V=max(early[pre]),peak_B_V=max(delay),B_pre_abs_V=maxabs(delay[pre]),
                      peak_unit_B_pre_delta_m_s2=max(maxabs(local[key(other,i)][pre]-9.80665) for i in range(3)),
                      A_gap_min_V=min(early[gap]),A_gap_max_V=max(early[gap]),A_at_B_start_V=early[np.where(~pre)[0][0]])
        out['FOH_Rmean_RV_Lmean_LV']=g
        assert maxabs(g[:,ii-1]-9.80665-.8*A)<1e-10 and maxabs(g[:,jj-1]-9.80665-.8*B2)<1e-10
    else:
        for i in range(3):
            assert maxabs(local[key(side,i)][:,9]-.17*(A-B2))<1e-12
            assert maxabs(local[key(other,i)][:,9]+.17*(A-B2))<1e-12
        metric.update(B_positive_omega_before_second=max(0.,max(local[key(other,0)][pre,9])),
                      peak_abs_local_alpha=maxabs(alpha),peak_abs_normal_omega=maxabs(omega))
    name=fam+'_candidate_'+('f' if sign==1 else 'r')
    np.savez_compressed(C/(name+'.npz'),**out,**local)
    return name,metric
js('stagger.json',dict(candidate(k,sig) for k in 'ZX' for sig in [1,-1]))
mat=np.array([[-1e-6/80e-9,1e-6/80e-9],[1e-6/37.6e-9,-(1e-6+1/4.7e6)/37.6e-9]])
table('history.csv','gap_s h1_from_h1 h1_from_h2 h2_from_h1 h2_from_h2',[[t,*expm(t*mat).ravel()] for t in (0,.1,.2,.3,.45,.6,.9)])
spec=list(csv.reader(track(A/'MOTHERS.csv').read_text(encoding='utf-8-sig').splitlines()))
table('B2.csv','ID 对象 类别 AB规范行摘要 C实现或保留',[[x[0],x[1],x[2],x[6],note] for x,note in zip(spec[1:],[
    'Z_* g0_sensor','X_* fork_g0','addresses, bindings, pins','sigma_pair preserved as subset','sigma_pair__sigma_dual.diff','sigma_dual__sigma_dual_open.diff','pulse_inv per direction','isolated_bias 7/8, load_driver','theta_core independent','pins and fanout','M11 and theta_core__theta_isolated.diff',
    'E reserved, no pin change','deferred','deferred','deferred','deferred','excluded','E deferred','excluded','model only, no execution'],strict=True)])
audit()
assert all(sha(W/path)==val for path,val in sources.items())
table('sources.csv','source_relative_to_workspace SHA256',sorted(sources.items()))

