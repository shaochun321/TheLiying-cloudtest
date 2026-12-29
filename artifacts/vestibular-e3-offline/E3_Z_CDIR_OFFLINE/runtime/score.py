"""G270 forward native-grid evidence. One full case cannot establish causal necessity."""
import csv, gzip, json, tempfile
from collections import defaultdict
import numpy as np
from bridge import SOURCE, ROWS, require, gate, save_new, numeric_review
YES,NO,NA='OBSERVED','NOT OBSERVED','UNMEASURED'

def rows(name):
    with (SOURCE/(name+'.csv')).open(encoding='utf-8-sig') as f:
        return list(csv.DictReader(f))

def devices():
    cards={r['device']:r for r in rows('incidence')}
    out={}
    cols=gate.spec(SOURCE)
    for k in rows('observations'):
        name=k['candidate_raw_name']
        if not name.startswith('i(@'): continue
        dev=name[3:-5]
        pins=cards[dev]['terminals'].split()
        require(pins==k['node_or_DGSB'].split() and len(pins)==4,'DGSB')
        require(all(p=='0' or 'v('+p+')' in cols for p in pins),'voltage coverage')
        out[dev]=(name,pins,{'pch':-1,'nch':1}[cards[dev]['parameters'].split()[0]])
    require(len(out)==250,'current coverage')
    return out

def peak(x):
    return float(np.max(np.abs(x)))

def measure(r,t,x):
    """Update an integral including precisely one cross-block interval."""
    if not len(t): return
    if not r:
        r.update(first=x[0],start=t[0],min=x.min(),max=x.max(),left=0.,right=0.,absolute=0.,rows=0)
    r['rows']+=len(t)
    if 'last' in r:
        require(t[0]>r['end'],'duplicate/reversed boundary')
        t=np.r_[r['end'],t]
        x=np.r_[r['last'],x]
    dt=np.diff(t)
    r['left']+=dt@x[:-1]
    r['right']+=dt@x[1:]
    r['absolute']+=dt@((abs(x[:-1])+abs(x[1:]))*.5)
    r.update(net=(r['left']+r['right'])*.5,last=x[-1],end=t[-1],
             min=min(x.min(),r['min']),max=max(x.max(),r['max']))

def consistent(r):
    return abs(r['left']-r['right'])<=max(1e-11,.01*r['absolute'])

def span(mask):
    return np.flatnonzero(np.diff(np.r_[False,mask,False])).reshape(-1,2)

def edge(t,i,prev):
    return [t[i-1] if i else prev,t[i]]

def sharp(b):
    return b and b[0] is not None and b[1]>b[0] and b[1]-b[0]<=.000100000001

def scalar(x):
    return x.item()

class Events:
    """Full events to disk, bounded summaries. Never silently qualify on truncated lists."""
    def __init__(self,f):
        self.f=f
        self.open={}
        self.out=defaultdict(list)
        self.count=defaultdict(int)
    def close(self,k,b):
        e=self.open.pop(k)
        e.update(end=b,valid=e['peak']>=.9)
        self.f.write(json.dumps([k,e],default=scalar)+'\n')
        self.count[k]+=1
        if len(self.out[k])<128: self.out[k].append(e)
    def update(self,k,t,v,prev):
        if k in self.open and v[0]<.5:
            self.close(k,edge(t,0,prev))
        for i,j in span(v>=.5):
            e=self.open.setdefault(k,dict(start=edge(t,i,prev),peak=0.))
            e['peak']=max(e['peak'],v[i:j].max())
            if j<len(t): self.close(k,edge(t,j,prev))
    def finish(self):
        for k in list(self.open): self.close(k,None)

class Block:
    def __init__(self,data,dev,report=None):
        self.t=data['time']
        self.v=lambda k: np.zeros_like(self.t) if k=='0' else data['v('+k+')']
        self.dev=dev
        self.id={}
        for name,(col,(d,g,s,_),ty) in dev.items():
            ds=ty*(self.v(d)-self.v(s))
            x=self.id[name]=-ty*np.where(ds<0,-1.,1.)*data[col]
            if report is not None:
                r=report['channels'].setdefault(name,dict(type=ty,reverse=0,zero=0,injected_C={},peak_A=0.))
                r['reverse']+=int((ds<0).sum())
                r['zero']+=int((ds==0).sum())
                r['peak_A']=max(r['peak_A'],peak(x))
                gs=self.v(g)-self.v(s)
                r.update(vgs_min=min(r.get('vgs_min',gs[0]),gs.min()),vgs_max=max(r.get('vgs_max',gs[0]),gs.max()))
                measure(r['injected_C'],self.t,x)
def exact_medians(file,names):
    # Row-major rest samples only. Select the two central IEEE-754 order statistics
    # by chunked radix counts if the rest segment exceeds the small working buffer.
    n=file.tell()//(8*len(names))
    require(n>1,'rest absent')
    file.seek(0)
    if n<=16384:
        return dict(zip(names,np.median(np.fromfile(file,'<f8').reshape(n,-1),axis=0)))
    width=len(names)
    values=[]
    for rank in ((n-1)//2,n//2):
        k=np.full(width,rank,dtype=np.int64)
        prefix=np.zeros(width,dtype=np.uint64)
        for shift in range(56,-1,-8):
            count=np.zeros((width,256),dtype=np.int64)
            file.seek(0)
            for i in range(0,n,ROWS):
                bits=np.fromfile(file,'<u8',min(ROWS,n-i)*width).reshape(-1,width)
                key=bits^np.where(bits>>63,np.uint64(2**64-1),np.uint64(2**63))
                match=(key>>(shift+8))==prefix if shift<56 else np.ones_like(key,bool)
                for j,x in enumerate(((key>>shift)&255).T):
                    count[j]+=np.bincount(x[match[:,j]].astype(int),minlength=256)
            cs=count.cumsum(axis=1)
            part=(cs<=k[:,None]).sum(axis=1)
            k-=np.where(part,cs[np.arange(width),part-1],0)
            prefix=(prefix<<8)|part.astype(np.uint64)
        values.append((prefix^np.where(prefix>>63,np.uint64(2**63),np.uint64(2**64-1))).view('<f8'))
    return dict(zip(names,np.mean(values,axis=0)))


STATION={'r':'xy_xplus','l':'xy_xminus'}
def signals(v):
    events,loads={},{}
    for a in 'lr':
        n=STATION[a]
        rail=v(n+'_rail')
        events[a+'.col']=v('xg_'+n+'.reverse_front_p_col_q')/rail
        events[a+'.p']=v(n+'_p')/rail
        events[a+'.hold']=1-v(n+'_aqb')/rail
        front='xg_'+n+'.reverse_front_n_'
        events[a+'.neg_col']=v(front+'col_q')/rail
        events[a+'.neg_p']=v(front+'op_p')/rail
        events[a+'.neg_hold']=1-v(front+'op_aqb')/rail
    for d in 'fr':
        for s in ('full','open','restored'):
            label='sigma.'+d+'.'+s
            rail=v('rail_'+s)
            for name in ('q','p','pb'):
                x=v(name+'_'+d+'_'+s)/rail
                events[label+'.'+name]=1-x if name=='pb' else x
            qb='s'+d+'_aqb' if s=='full' else 'xs_'+s+'.reverse_full_sgw12'+d+'_op_aqb'
            events[label+'.hold']=1-v(qb)/rail
            loads[label]=v('load_'+d+'_'+s)-v('mid_'+s)
        for arm in ('ab','aonly','bonly','neither','cut','restored'):
            tag=d+'_'+arm
            label='theta.'+d+'.'+arm
            rail=v('rail_'+tag)
            events[label+'.q']=v('tq_'+tag)/rail
            stem='xtheta_'+tag+'.reverse_full_pn_op_'
            events[label+'.p']=v(stem+'p')/rail
            events[label+'.hold']=1-v(stem+'aqb')/rail
            loads[label]=v(('theta_' if arm=='restored' else '')+'load_'+tag)-v('mid_'+tag)
        events['theta.'+d+'.read']=v('t'+d+'_aq')/v('rail_'+d+'_ab')
        for k in ('q','op_p','op_aq'):
            events['cd.'+d+'.'+k]=v('xcd.fr_full_cdw12'+d+'_'+k)/v('rail_cd')
        events['buffer.'+d+'.hcg']=v('xcd.fr_full_cdw12'+d+'_hcg')/v('rail_cd')
        loads['cd.'+d]=v('xcd.fr_full_load_'+('pos' if d=='f' else 'neg'))-v('mid_cd')
    return events,loads

def stretch(acc,t,mask):
    if not len(t): return
    start=acc.get('pending')
    if not mask[0]: start=None
    for i,j in span(mask):
        a=start if i==0 and start is not None else t[i]
        if t[j-1]-a>=acc.get('seconds',0):
            acc.update(seconds=t[j-1]-a,interval=[a,t[j-1]])
        start=a if j==len(t) else None
    acc['pending']=start if mask[-1] else None

def limits(r,x):
    r.update(lo=min(r.get('lo',x[0]),x.min()),hi=max(r.get('hi',x[0]),x.max()))

def survey(cap,link,report,ev,dev,rest):
    prev=None
    domains=rows('supply')
    for data in cap.blocks(link):
        b=Block(data,dev,report)
        t,v=b.t,b.v
        report['rows']+=len(t)
        for a in domains:
            name=a['domain']
            r=report['supply'].setdefault(name,{'por_ok':True,'current':{}})
            rail=v(a['rail'])
            require(rail.min()>0,'nonpositive operating rail')
            inst=('xg_' if name.startswith('xy_x') else 'xbias_')+name
            ok=(v(a['por'])<.1*rail)&(v(inst+'.reverse_por_ok')>.9*rail)
            if not ok.all():
                r['por_ok']=False
                r.setdefault('first_abnormal_s',t[np.flatnonzero(~ok)[0]])
            for key in ('rail','rest','mid','thr','por'):
                limits(r.setdefault(key,{}),v(a[key]))
            measure(r['current'],t,data['i('+a['source']+')'])
        dig,loads=signals(v)
        for name,x in dig.items(): ev.update(name,t,x,prev)
        ix=(t>=.1)&(t<.2)
        if ix.any(): rest.write(np.column_stack([x[ix] for x in loads.values()]).astype('<f8').tobytes())
        for s in 'lr':
            k=STATION[s]+'_'
            x=v(k+'hist')-v(k+'zero')
            state=report['hist_minus_zero_V'].setdefault(s,{})
            limits(state,x)
            if 'return' not in state:
                ix=np.flatnonzero((t>=3.)&(x>.001))
                if len(ix): state.setdefault('positive',edge(t,ix[0],prev))
                if 'positive' in state:
                    ix=np.flatnonzero((t>state['positive'][1])&(x<=0))
                    if len(ix):state['return']=edge(t,ix[0],prev)
        prev=t[-1]
    ev.finish()
    return exact_medians(rest,list(loads))

def clocks(events,report,d):
    leading,other=('r','l') if d=='f' else ('l','r')
    def start(k):
        return next((e['start'] for e in events.get(k,[]) if e['valid']),None)
    stop=[3.15]
    port=report['hist_minus_zero_V'][leading]
    if 'return' in port:stop.append(port['return'][0])
    if 'positive' not in port:stop.append(3.)
    for key in ('col','p','hold'):
        stop.extend(e['start'][0] for e in events.get(other+'.'+key,[]) if e['start'][1]>=3.)
    stop.extend(x['first_abnormal_s'] for x in report['supply'].values() if not x['por_ok'])
    keys=[leading+'.hold','sigma.'+d+'.full.hold',other+'.p','theta.'+d+'.ab.q','theta.'+d+'.read','cd.'+d+'.q']
    times={k:start(k) for k in keys}
    sh=next((e for e in events.get(keys[1],[]) if e['valid']),None)
    times['sigma_release']=sh['end'] if sh else None
    lead=next((e for e in events.get(keys[0],[]) if e['valid']),None)
    times['G0_release']=lead['end'] if lead else None
    read=times[keys[4]]
    q=times[keys[5]]
    times['read_release']=next((e['end'] for e in events.get(keys[4],[]) if e['valid']),None)
    times['buffer_hcg']=start('buffer.'+d+'.hcg')
    times['first_q_exit']=next((e['end'] for e in events.get(keys[5],[]) if e['valid']),None)
    qs=[e['start'] for e in events.get(keys[5],[]) if e['valid']]
    times['second_q']=qs[1] if len(qs)>1 else None
    times['opposite_sigma']=start('sigma.'+('r' if d=='f' else 'f')+'.full.hold')
    for key in ('op_p','op_aq'):
        times['cd_'+key]=start('cd.'+d+'.'+key)
    return dict(first_end=min(stop),edges=times,read=read,q=q,windows={},snapshots={},
                read_to_q_resolved=bool(sharp(read) and sharp(q) and read[1]<q[0]))

def inspect(b,d,r,med,rows_for_score):
    v,t=b.v,b.t
    sgn=1 if d=='f' else -1
    lead,other=('r','l') if d=='f' else ('l','r')
    z='xcd.fr_full_cdw12'+d+'_'
    base='n.xcd.nfr_full_cdw12'+d+'_'
    def node(k): return v(z+k)
    def inj(k): return b.id[base+k]
    diff=sgn*(v('plus_full')-v('div_full'))
    edge_i=sgn*(v('div_full')-v('minus_full'))/8e5
    i1,i2=[b.id['n.xs_full.nreverse_full_spwi'+k+'_cp'] for k in '12']
    occupied=v(STATION[lead]+'_aqb')<=.1*v(STATION[lead]+'_rail')
    other_off=v(STATION[other]+'_aqb')>=.9*v(STATION[other]+'_rail')
    first=(t>=3.)&(t<r['first_end'])
    stretch(r.setdefault('exclusive',{}),t,first&occupied&other_off&(sgn*(i1-i2)>=1e-7))
    stretch(r.setdefault('spatial',{}),t,first&(diff>=.005)&(edge_i>=2e-8))
    digital,loads=signals(v)
    tail=t>=4.90
    if tail.any():
        r['released']=r.get('released',True) and all(x[tail].max()<=.1 for name,x in digital.items() if not name.startswith('buffer.'))
    for name in ('rail','mid','rest'):
        x=v(name+'_cd')
        for other_domain in ('full',d+'_ab'):
            k=name+'_cd_minus_'+other_domain
            limits(r.setdefault('domains',{}).setdefault(k,{}),x-v(name+'_'+other_domain))

    vm=node('vm')
    currents={k:inj(k) for k in ('hsf_sw','hcf_sw','st_mh','st_mp','rm_md','rm_mo','kh','kp','dis','sh1','sh2','porm')}
    currents['drive']=b.id['n.xcd.nfr_full_agw12'+d+'_cp']
    currents['vm_net']=sum(inj(k) for k in ('rm_mo','kh','dis','sh1','porm'))-(vm-v('rest_cd'))/1e6
    currents['i800']=edge_i
    currents['theta_mo']=b.id['n.xtheta_'+d+'_ab.nreverse_full_pn_rm_mo']
    values={n:node(n) for n in ('hs','hc','hcb','hcg','kx','mi','st_x','vm','h','ko1','rec','op_at')}
    values.update(delta=diff,vm_h=vm-node('h'),h1=v('h1_'+d+'_ab'),h2=v('h2_'+d+'_ab'),
                  tm_trip=v('tm_'+d+'_ab')-v('trip_'+d+'_ab'),theta_read=v('t'+d+'_aq'),
                  sigma_hold=v('s'+d+'_aqb'),load=loads['cd.'+d]-med['cd.'+d])
    for k in ('hs','hc'):
        x,y=node(k+'f_h1'),node(k)
        values[k+'_first']=x
        currents[k+'_write_R']=(node(k+'f_sd')-x)/1e5
        currents[k+'_exchange']=(x-y)/1e6
        currents[k+'_leak']=y/4.7e6
    for a,n in STATION.items():
        values[a+'_hist_delta']=v(n+'_hist')-v(n+'_zero')
        values[a+'_input_mean']=sum(v(f'{a}_stone_z_{i}_input') for i in range(3))/3
        values[a+'_aqb']=v(n+'_aqb')
        values[a+'_p']=v(n+'_p')
    for domain in rows_for_score:
        for key in ('rail','mid','rest','thr','por'):
            values[domain[key]]=v(domain[key])
    currents['sigma_drive']=b.id['n.xload_'+d+'_full.nreverse_full_pn_drive_cp']
    currents['theta_drive']=b.id['n.xtheta_'+d+'_ab.nreverse_full_pn_drive_cp']
    for target,threshold,label in [(values['load'],.091490315,'cd_load'),
         (loads['sigma.'+d+'.full']-med['sigma.'+d+'.full'],.01,'sigma_load'),
         (loads['theta.'+d+'.ab']-med['theta.'+d+'.ab'],.01,'theta_load')]:
        hits=np.flatnonzero(target>=threshold)
        if len(hits):
            r.setdefault('thresholds',{}).setdefault(label,edge(t,hits[0],r.get('previous_t')))
    r['previous_t']=t[-1]
    for name,pair in r['edges'].items():
        if not pair:continue
        for side,stamp in zip(('before','after'),pair):
            if stamp is None or not t[0]<=stamp<=t[-1]:continue
            i=t.searchsorted(stamp)
            require(t[i]==stamp,'snapshot alignment')
            r['snapshots'][name+'.'+side]=dict(time_s=stamp,V={k:x[i] for k,x in values.items()},
                                               drain_A={k:x[i] for k,x in currents.items()})
    masks={'first':first,'tail':t>=4.90,'all':np.ones_like(t,bool)}
    masks.update(rest=(t>=.1)&(t<.2),pre_motion=t<3.,lobe1=(t>=3.)&(t<3.15),
                 zero_diff=(t>=3.15)&(t<3.42),lobe2=(t>=3.42)&(t<3.57),post_lobe2=t>=3.57)
    for label,begin,end in [('sigma_write','sigma.'+d+'.full.hold','sigma_release'),
                            ('after_write_to_read','sigma_release','theta.'+d+'.read'),
                            ('G0_gap','G0_release',other+'.p'),
                            ('q1','cd.'+d+'.q','first_q_exit'),
                            ('q1_to_q2','first_q_exit','second_q'),
                            ('read_active','theta.'+d+'.read','read_release')]:
        a,zend=r['edges'][begin],r['edges'][end]
        if a and zend and zend[0] is not None and a[1]<zend[0]:
            masks[label]=(t>=a[1])&(t<=zend[0])
    if r['read']:
        masks['read_onward']=t>=r['read'][1]
        if r['read_to_q_resolved']: masks['read_to_q']=(t>=r['read'][1])&(t<=r['q'][0])
    if r['q']: masks['after_q']=t>=r['q'][1]
    if r['read']:
        masks['before_read']=t<r['read'][0] if r['read'][0] is not None else t<0
    for name,m in masks.items():
        if not m.any():continue
        w=r['windows'].setdefault(name,dict(V={},A={},loads={}))
        for k,x in values.items(): limits(w['V'].setdefault(k,{}),x[m])
        for k,x in currents.items():measure(w['A'].setdefault(k,{}),t[m],x[m])
        for k in ('hs','hc'):
            a=w['A'][k+'_write_R']
            for field,key in [('first',k+'_first'),('second',k)]:
                a.setdefault('first_'+field+'_V',values[key][m][0])
                a['last_'+field+'_V']=values[key][m][-1]
        w['A']['vm_net'].setdefault('first_V',vm[m][0])
        w['A']['vm_net']['last_V']=vm[m][-1]
        for k,load in loads.items():
            if k!='cd.'+d and not k.startswith(('theta.'+d+'.','sigma.'+d+'.')):continue
            item=w['loads'].setdefault(k,dict(resistor_C={},corrected_C={}))
            delta=load[m]-med[k]
            limits(item,delta)
            item['peak_increment_C']=1e-7*item['hi']
            measure(item['resistor_C'],t[m],load[m]/1e5)
            measure(item['corrected_C'],t[m],delta/1e5)
    for k in ('initial','tail','all'):
        m={'initial':t<.2,'tail':t>=4.9,'all':t>=0}[k]
        if not m.any():continue
        w=r.setdefault(k,{})
        for name,x in [('sense',diff),('plus_mid',v('plus_full')-v('mid_full')),
                       ('minus_mid',v('minus_full')-v('mid_full')),('open_vs_full',v('rail_open')-v('rail_full'))]:
            w[name]=max(w.get(name,0.),peak(x[m]))
        w['load']=max(w.get('load',0.),max(peak((x[m]-med[n])) for n,x in loads.items() if not n.startswith('cd.')))
        w['cd_load']=max(w.get('cd_load',0.),peak(values['load'][m]))

def score(cap,link,case,dest):
    dest.mkdir()
    report=dict(case=case,rows=0,channels={},supply={},hist_minus_zero_V={},causal_necessity=NA,conflict_inhibition=NA)
    dev=devices()
    with gzip.open(dest/'events.jsonl.gz','xt') as stream,tempfile.TemporaryFile(dir='/tmp') as rest:
        ev=Events(stream)
        med=report['rest_V']=survey(cap,link,report,ev,dev,rest)
    report['events']=ev.out
    report['counts']=ev.count
    report['summary_complete']=all(len(ev.out[k])==n for k,n in ev.count.items())
    report['por_ok']=all(x['por_ok'] for x in report['supply'].values())
    directions=report['directions']={d:clocks(ev.out,report,d) for d in 'fr'}
    domains=rows('supply')
    for data in cap.blocks(link,False):
        b=Block(data,dev)
        for d,r in directions.items():inspect(b,d,r,med,domains)
    for d,r in directions.items():
        q=r['q']
        r['q_event']=YES if q else (NO if report['summary_complete'] else NA)
        r['sigma_screen']=dict(exclusive_ms=1e3*r['exclusive'].get('seconds',0),
                               spatial_ms=1e3*r['spatial'].get('seconds',0))
        r['sigma_screen']['both_durations_pass']=min(r['sigma_screen'].values())>=1
        release=r['edges']['sigma_release']
        r['sigma_before_theta']=NA
        if sharp(release) and sharp(r['read']):
            if release[1]<r['read'][0]:
                r['sigma_before_theta']='first hold released'
            elif release[0]>r['read'][1] and r['edges']['sigma.'+d+'.full.hold'][1]<r['read'][0]:
                r['sigma_before_theta']='first hold still active'
        r['post_q_peak']=r['windows'].get('after_q',{}).get('V',{}).get('load',{}).get('hi')
        r['causal_timing_screen']=dict(read_before_q=r['read_to_q_resolved'],
            load_after_q=bool(sharp(q) and sharp(r.get('thresholds',{}).get('cd_load')) and q[1]<r['thresholds']['cd_load'][0]))
        r['required_review']='actual write current, re-entry, conflict, supply, controls and integrated charge'

        r['peak_comparison']=r['windows']['all']['loads']['cd.'+d]['hi']>=.091490315
        r['quiet_comparison']=r['all']['cd_load']<.005
        r['local_tail_load']=r['tail']['load']<.001 and r['tail']['cd_load']<=.005
        r['tail_screen']=r['released'] and r['local_tail_load'] and max(r['tail']['plus_mid'],r['tail']['minus_mid'])<.005
        r['relationship']=NA
        for w in r['windows'].values():
            net=w['A']['vm_net']
            w['vm_unexplained_C']=75e-9*(net['last_V']-net['first_V'])-net['net']
            for k in ('hs','hc'):
                w[k+'_residual_C']=[
                    80e-9*(w['A'][k+'_write_R']['last_first_V']-w['A'][k+'_write_R']['first_first_V'])-w['A'][k+'_write_R']['net']+w['A'][k+'_exchange']['net'],
                    37.6e-9*(w['A'][k+'_write_R']['last_second_V']-w['A'][k+'_write_R']['first_second_V'])-w['A'][k+'_exchange']['net']+w['A'][k+'_leak']['net']]
            for load in w['loads'].values():
                load['local_10mV_1nC']=load['hi']>=.01 and load['peak_increment_C']>=1e-9
                load['integration_consistent']=consistent(load['corrected_C'])
    require(case=='f','single forward case')
    report['profile']='G270_f; f=right first; r=counter; single-field screens only'
    report['review']='Evidence only. Review interventions, actual overlapping windows, supply and step qualification independently.'
    save_new(dest/'SCORE.json',json.dumps(report,default=scalar,allow_nan=False).encode())
    return report
