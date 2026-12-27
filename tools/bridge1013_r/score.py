"""Z270, two ordered passes. No simulator, interpolation, event substitution or full-frame cache."""
import csv, gzip, json, tempfile
from collections import defaultdict
import numpy as np
from bridge import SOURCE, ROWS, require, gate, save_new, MiB, resources

ARMS='ab aonly bonly neither cut restored'.split()
WRITERS=('ab','cut','restored')
PARENTS={'f':('xy_xplus','xy_xminus'),'r':('xy_xminus','xy_xplus')}
TARGET='r'
STATIONS=PARENTS[TARGET]
TAGS=[d+'_'+a for d in PARENTS for a in ARMS]
READ=('st_mh','st_mp','rm_md','rm_mo','drive_cp')
AMP=('hp_sw','rr','i12','leak','tm_leak','tm_balance','load_R','load_R_total','dis','sh1','porm','kporclamp',*READ)
YES,NO,NA='OBSERVED','NOT OBSERVED','UNMEASURED'
SECOND=3.420

def devices():
    def rows(name):
        with (SOURCE/('Z_THETA_'+name+'.csv')).open(encoding='utf-8-sig') as f:
            return list(csv.DictReader(f))
    cards={r['instance']:r['expanded_nodes_then_parameters'].split() for r in rows('cards')}
    out={}
    cols=gate.spec(SOURCE)
    for r in rows('observations'):
        k=r['candidate_raw_name']
        if k.startswith('i(@'):
            key=k[3:-5].removeprefix('n.')
            c=cards[key]
            require(c[:4]==r['node_or_DGSB'].split() and key not in out,'DGSB')
            require(all(n=='0' or 'v('+n+')' in cols for n in c[:4]),'terminal voltage')
            out[key]=(k,c[:4],{'pch':-1,'nch':1}[c[4]])
    require(len(out)==130,'Id count')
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
    return b and b[1]>b[0] and b[1]-b[0]<=.000100000001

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
    def arm(self,tag):
        v=self.v
        stem='xtheta_'+tag+'.reverse_full_'
        def node(k): return v(k+'_'+tag)
        def pn(k): return v(stem+'pn_'+k)
        def device(k): return 'xtheta_'+tag+'.nreverse_full_'+('' if k=='hp_sw' else 'pn_')+k
        z={k:node(k) for k in ('h1','h2','tm','trip','tq','rail','mid')}
        z.update({k:pn(k) for k in ('st_x','mi','qb','op_at','op_aq','op_aqb','op_p','drive_cg')})
        z.update({k:self.id[device(k)] for k in (*READ,'hp_sw','dis','sh1','porm','kporclamp')})
        z.update(L=node('load')-z['mid'],margin=z['tm']-z['trip'],rr=(v(stem+'hp_sd')-z['h1'])/1e5,
                 i12=(z['h1']-z['h2'])/1e6,leak=z['h2']/4.7e6,tm_leak=(z['tm']-node('rest'))/1e6,
                 mh_vgs=v(self.dev[device('st_mh')][1][1])-z['st_x'],mp_vgs=v(self.dev[device('st_mp')][1][1]))
        z['tm_balance']=z['rm_mo']+z['dis']+z['sh1']+z['porm']-z['tm_leak']
        if tag.endswith('_cut'): z['dummy']=self.id['xtheta_'+tag+'.nread_dummy']
        return z

def station(v,s,negative=False):
    rail=v(s+'_rail')
    stem='xg_'+s+'.reverse_front_'+('n_' if negative else 'p_')
    return dict(col=v(stem+'col_q')/rail,p=v(stem+'op_p' if negative else s+'_p')/rail,
                hold=1-v(stem+'op_aqb' if negative else s+'_aqb')/rail)

def bounds(dst,x):
    if len(x):
        dst[:]=[min(dst[0],x.min()),max(dst[1],x.max())] if dst else [x.min(),x.max()]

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

def survey(blocks,dev,report,events,rest):
    prev=0.
    extrema={tag:dict(whole=[],pre=[],tail=[],h1=[],h2=[]) for tag in TAGS}
    names=[(tag,k) for tag in TAGS for k in ('hp_sw','rr','L',*READ)]
    tail_rows=0
    for data in blocks:
        b=Block(data,dev,report)
        t,v=b.t,b.v
        baseline=(t>=.1)&(t<.2)
        tail=t>=4.9
        tail_rows+=int(tail.sum())
        if not report['rows']:
            values={k:x[0] for k,x in data.items()}
            report.update(first_frame_gates=gate.ready(values),initial_aux=gate.auxiliary(values))
        report['rows']+=len(t)
        for k,x in data.items():
            if k.startswith('i(v'):
                measure(report['supply'].setdefault(k,{}),t,x)
        def por(name,rail,reset,ok):
            require(np.all(rail>0),'invalid rail')
            bad=np.flatnonzero((reset>=.1*rail)|(ok<=.9*rail))
            if bad.size: report['por_faults'].setdefault(name,edge(t,bad[0],prev))
        for s in STATIONS:
            por(s,v(s+'_rail'),v(s+'_por'),v('xg_'+s+'.reverse_por_ok'))
            history=report.setdefault('physical',{}).setdefault(s,{})
            side='r' if s=='xy_xplus' else 'l'
            analog=dict(hist_minus_zero=v(s+'_hist')-v(s+'_zero'),rail=v(s+'_rail'),mid=v(s+'_mid'),
                        slow=v('xg_'+s+'.reverse_front_x_m'))
            for j in range(3):
                for key in ('input','base','tap'):
                    analog[f'{key}_{j}']=v(f'{side}_stone_z_{j}_{key}')
            for phase,mask in [('first',(t>=3)&(t<3.15)),('gap',(t>=3.15)&(t<SECOND)),
                               ('second',(t>=SECOND)&(t<3.57)),('tail',tail)]:
                if mask.any():
                    for k,y in analog.items():
                        bounds(history.setdefault(phase,{}).setdefault(k,[]),y[mask])
            for negative in (False,True):
                for name,x in station(v,s,negative).items():
                    events.update(s+('.neg.' if negative else '.')+name,t,x,prev)
                    if np.any(x[tail]>=.5) or (name=='hold' and np.any(x[tail]>.1)):
                        report['tail_silent']=False
        waves={}
        for tag in TAGS:
            z=waves[tag]=b.arm(tag)
            rail=z['rail']
            por(tag,rail,v('por_'+tag),v('xbias_'+tag+'.reverse_por_ok'))
            for name,x in [('q',z['tq']/rail),('p',z['op_p']/rail),('hold',1-z['op_aqb']/rail),
                           ('tm_trip',(z['margin']>=0).astype(float))]:
                events.update(tag+'.'+name,t,x,prev)
                if name!='tm_trip' and (np.any(x[tail]>=.5) or (name=='hold' and np.any(x[tail]>.1))):
                    report['tail_silent']=False
            e=extrema[tag]
            for k in ('h1','h2'):
                bounds(e[k],z[k])
                e.setdefault('initial_'+k,z[k][0])
                e['end_'+k]=z[k][-1]
            bounds(e['whole'],z['L'])
            bounds(e['pre'],z['L'][t<.2])
            bounds(e['tail'],z['L'][tail])
        if baseline.any():
            require(resources(SOURCE)['tmp']>640*MiB,'rest scratch reserve')
            np.column_stack([waves[tag][k][baseline] for tag,k in names]).tofile(rest)
        prev=t[-1]
    events.finish()
    require(tail_rows>=2 and len(report['supply'])==14 and abs(prev-5.)<1e-10,'survey extent')
    med=exact_medians(rest,names)
    report.update(rest_bytes=rest.seek(0,2),por_ok=not report['por_faults'],events=events.out,
                  event_counts=events.count,summary_overflow=any(n>128 for n in events.count.values()),extrema=extrema)
    for tag,e in extrema.items():
        e['rest']={k:x for (a,k),x in med.items() if a==tag}
        for k in ('whole','pre','tail'):
            e['dL_'+k+'_abs_V']=peak(np.asarray(e[k])-med[tag,'L'])
        if e['dL_tail_abs_V']>=.001: report['tail_silent']=False
    for ch in report['channels'].values():
        ch['injected_C']['consistent']=consistent(ch['injected_C'])

def first(events,key):
    return next(iter(events.get(key,())),None)

def mark(out,name,t,mask,prev):
    if name not in out:
        idx=np.flatnonzero(mask)
        if idx.size: out[name]=edge(t,idx[0],prev)

def write_plateau(a,t,active,quiet,ds,dr,prev,release,z):
    """Latch first quiet span, keeping h2 extrema even across a block boundary."""
    a['sw_positive'] |= bool(np.any(active & (ds>1e-9)))
    a['rr_positive'] |= bool(np.any(active & (dr>1e-9)))
    if 'active' not in a:
        mark(a,'active',t,active & ~quiet,prev)
        if 'active' not in a: return
    if 'plateau' not in a:
        for i,j in span(active & quiet & (t>a['active'][1])):
            start=a.pop('pending',None) if i==0 else None
            if not start:
                start=edge(t,i,prev)
                a['h2_gap_V']=[]
                a.pop('off_state',None)
            if t[j-1]-start[1]>=.001-1e-13:
                a['plateau']=start
                break
            if j==len(t): a['pending']=start
        if not (active[-1] and quiet[-1]): a.pop('pending',None)
    onset=a.get('plateau',a.get('pending'))
    if onset:
        off=max(onset,release,key=lambda x:x[1])
        if 'plateau' in a: a['off']=off
        m=active & (t>=off[1])
        if m.any():
            bounds(a['h2_gap_V'],z['h2'][m])
            a.setdefault('off_state',{k:z[k][m][0] for k in ('h1','h2','i12','leak')})
            a['h2_change_V']=z['h2'][m][-1]-a['off_state']['h2']

def make_window(report,d,paired):
    lead,late=PARENTS[d]
    ev=report['events']
    A=first(ev,lead+'.hold')
    B=first(ev,late+'.p')
    pulse=bool(B and B['end'] and B['end'][1]+.020<=5.)
    early=any(e['start'][1]<SECOND for k in ('col','p','hold') for e in ev.get(late+'.'+k,[]))
    bounds=[B['start'][0]-.001,B['end'][1]+.020] if pulse else [0.,5.]
    arm=lambda:dict(sw_positive=False,rr_positive=False,reopened=False,integrals={},changes={},
                    preloaded=False,undershoot_s=0.,mh_peak_A=-1.,supply_diff=0.)
    return dict(A=A,B=B,early_B=early,complete_pulse=pulse,limits=bounds,
                scope='B outward' if pulse else 'full trace',late_read=NA,history_necessity=NA,
                isolation_eligible=False,screen_for_review=False,arms={arm_id:arm() for arm_id in ARMS},
                contrasts={k:{} for k in ('interaction','cut_loss','restore')},
                matched_control=paired,matched={},read_step_max_s=0.)

def read_arm(a,t,z,med,b,prev,ev):
    use=t>=b if b is not None else np.zeros(len(t),bool)
    a['preloaded'] |= bool(np.any(abs(z['L'][t<=b])>=.001)) if b is not None else False
    for k in READ:
        mark(a['changes'],k,t,abs(z[k]-med[k])>=1e-9,prev)
    for k,mask in [('first_load',z['L']>=.01),('first_drive',z['drive_cp']>=1e-9),('tm_trip',z['margin']>=0)]:
        mark(a,k,t,mask,prev)
    if np.any(use):
        a['post_peak']=max(a.get('post_peak',-np.inf),z['L'][use].max())
        a['drive_peak']=max(a.get('drive_peak',-np.inf),z['drive_cp'][use].max())
        mark(a,'drive_after_B',t,use & (z['drive_cp']>=1e-9),prev)
        mark(a,'load_after_B',t,use & (z['L']>=.01),prev)
    i=np.argmax(abs(z['st_mh']))
    if abs(z['st_mh'][i])>a['mh_peak_A']:
        a.update(mh_peak_A=abs(z['st_mh'][i]),mh_peak=dict(t=t[i],**{k:z[k][i] for k in ('h1','h2','i12','leak')}))
    under=z['st_x']<0
    a['undershoot_s']+=np.diff(np.r_[prev,t])@(under & np.r_[a.get('under',False),under[:-1]])
    a['under']=under[-1]
    a['q_high']=a.get('q_high',False) or np.any(z['tq']>=.5*z['rail'])
    for k,x in z.items():
        measure(a['integrals'].setdefault(k,{}),t,x)
    q=next((x for x in ev if b is not None and x['valid'] and x['start'][0]>b),None)
    if q:
        for name,mask in [('pre',t<=q['start'][0]),('post',t>=q['start'][0])]:
            if mask.any():
                for k in ('tm','rm_mo','sh1','porm','dis','tm_leak','tm_balance'):
                    measure(a.setdefault(name,{}).setdefault(k,{}),t[mask],z[k][mask])

def update_direction(out,d,t,v,waves,report,prev,scratch):
    lead,late=PARENTS[d]
    A,B=out['A'],out['B']
    b=B['start'][1] if B else None
    hold=1-v(lead+'_aqb')/v(lead+'_rail')
    low,high=out['limits']
    # t[0] is the carried point except at origin. Include it once if the lower
    # edge lies between it and the first new sample.
    fresh=t>prev if prev>=0 else np.ones(len(t),bool)
    if t[-1]<low or (prev>=high and prev>=0):
        w=np.zeros(len(t),bool)
    else:
        lo=0 if 'window_s' not in out else int(not fresh[0])
        lo=max(lo,int(t.searchsorted(low,'right'))-1)
        w=(np.arange(len(t))>=lo)&(np.arange(len(t))<=t.searchsorted(high))
    paired=out['matched_control']
    zread={}
    for arm,z in waves.items():
        tag=d+'_'+arm
        a=out['arms'][arm]
        med=report['extrema'][tag]['rest']
        z['load_R_total']=z['L']/1e5
        z['L']=z['L']-med['L']
        z['load_R']=z['L']/1e5
        z['Q_load']=z['L']*1e-7
        if paired:
            mask=fresh & (t>=paired[0]) & (t<=paired[1])
            if mask.any():
                for k in ('L','tq','tm','h1','h2','st_mh','st_mp','rm_mo','drive_cp'):
                    measure(out['matched'].setdefault(arm,{}).setdefault(k,{}),t[mask],z[k][mask])
        if B:
            for j,stamp in enumerate(B['start']):
                idx=np.flatnonzero((t==stamp)&fresh)
                if idx.size:
                    a['B_'+str(j)]={k:z[k][idx[0]] for k in ('h1','h2','margin','i12','leak')}
        if A and A['end'] and arm in WRITERS and (b is None or A['end'][1]<b):
            end=b if b is not None else 5.0001
            release=A['end']
            ds,dr=z['hp_sw']-med['hp_sw'],z['rr']-med['rr']
            quiet=(abs(ds)<=1e-9)&(abs(dr)<=1e-9)
            active=(t>=A['start'][1])&(t<end)
            before=max(0.,prev)
            write_plateau(a,t[fresh],active[fresh],quiet[fresh],ds[fresh],dr[fresh],before,release,
                          {k:z[k][fresh] for k in ('h1','h2','i12','leak')})
            mark(a,'release90',t,(t>=release[1])&(t<end)&(hold<=.1),before)
            in_scope=(t<=high)|w
            if np.any((t>=release[1])&in_scope&(hold>=.5)): a['reopened']=True
            if 'off' in a:
                if np.any((t>=a['plateau'][1])&in_scope&~quiet): a['reopened']=True
                if b is not None: a['gap_lower_s']=B['start'][0]-a['off'][1]
            wr=fresh & (t>=A['start'][1]-.010)&(t<end)
            if wr.any() and arm!='ab':
                r=a.setdefault('write_diff',{})
                for k in ('h1','h2','rail','mid','i12','leak','load_R_total'):
                    delta=z[k][wr]-waves['ab'][k][wr]
                    if k=='load_R_total':
                        r.setdefault('initial_L',abs(delta[0])*1e5)
                    else:
                        r[k]=max(r.get(k,0.),peak(delta))
                    if k in ('h1','h2'):
                        measure(r.setdefault(k+'_sq',{}),t[wr],delta**2)
            if b is not None and (w & (t>=b)).any() and arm!='ab':
                mask=w & (t>=b)
                a['kick']=max(a.get('kick',0.),*(peak((z[k]-waves['ab'][k])[mask]) for k in ('h1','h2')))
        if w.any():
            u=t[w]
            seg=zread[arm]={k:x[w] for k,x in z.items()}
            prev_s=out.get('window_s',[u[0],t[max(0,np.flatnonzero(w)[0]-1)]])[1]
            read_arm(a,u,seg,med,b,prev_s,report['events'].get(tag+'.q',[]))
            a['supply_diff']=max(a['supply_diff'],*(peak(seg[k]-zread['ab'][k]) for k in ('rail','mid')))
    if not w.any(): return
    for name in (lead,late):
        for suffix in ('p','aqb','rail','mid','hist','zero'):
            k=name+'_'+suffix
            measure(out.setdefault('parent_window',{}).setdefault(k,{}),u,v(k)[w])
    start,last=out.get('window_s',[u[0],u[0]])
    out.update(window_s=[start,u[-1]],read_step_max_s=max(out['read_step_max_s'],np.diff(np.r_[last,u]).max()))
    for k in zread['ab']:
        ab,ao,bo,ne,cut,res=(zread[arm][k] for arm in ARMS)
        for label,x in [('interaction',ab-ao-bo+ne),('cut_loss',ab-cut),('restore',res-ab)]:
            measure(out['contrasts'][label].setdefault(k,{}),u,x)
    # Optional exact chunks. Coverage of the full window always comes from verified RAW.
    if out['complete_pulse'] and scratch and not out.get('preview_full'):
        import io
        buf=io.BytesIO()
        np.savez_compressed(buf,time=u,**{arm+'_'+k:x for arm,z in zread.items() for k,x in z.items()})
        used=out.get('preview_bytes',0)
        if used+buf.tell()<=1024**2:
            save_new(scratch/(d+'_%06d.npz'%out.get('chunks',0)),buf.getvalue())
            out.update(preview_bytes=used+buf.tell(),chunks=out.get('chunks',0)+1)
        else:
            out['preview_full']=True

def decide(out,d,report):
    arms=out['arms']
    lead,late=PARENTS[d]
    events=report['events']
    B,A=out['B'],out['A']
    lo,hi=out['window_s']
    out['parent_B']=YES if B and B['valid'] else NO
    for arm,a in arms.items():
        tag=d+'_'+arm
        for group in ('integrals','pre','post'):
            if group not in a: continue
            r=a[group]
            a[group+'_tm_residual_C']=75e-9*(r['tm']['last']-r['tm']['first'])-r['tm_balance']['net']
            for k in (*AMP,'dummy'):
                if k in r: r[k]['consistent']=consistent(r[k])
        a.update(read_tq=NA,read_load=NA,late_write_ok=False)
        if not out['complete_pulse']: continue
        b=B['start'][1]
        q=[e for e in events.get(tag+'.q',[]) if e['start'][1]<=hi and (not e['end'] or e['end'][1]>lo)]
        a['new_q']=[e['start'] for e in q if e['valid'] and e['start'][0]>b]
        a['read_tq']=YES if any(sharp(x) for x in a['new_q']) else (NA if q else NO)
        a['read_load']=NA if a['preloaded'] else (YES if a['post_peak']>=.01 and a['post_peak']*1e-7>=1e-9 else NO)
        a['drive_load_order']=NA
        if a['new_q'] and a.get('drive_after_B') and a.get('load_after_B'):
            q0=a['new_q'][0]
            dr=a['drive_after_B']
            ld=a['load_after_B']
            if q0[1]<dr[0] and dr[1]<ld[0]: a['drive_load_order']=YES
            elif dr[1]<q0[0] or ld[1]<dr[0]: a['drive_load_order']=NO
        a['late_write_ok']=bool(A and A['end'] and a.get('off') and a.get('release90') and sharp(A['end']) and
            sharp(a['plateau']) and not a['reopened'] and a['sw_positive'] and a['rr_positive'] and a['gap_lower_s']>=.001-1e-13)
    if not out['complete_pulse'] or not A or not A['end']: return
    ab,cut,res=(arms[k] for k in WRITERS)
    for a in (cut,res):
        r=a.get('write_diff')
        if not r or not a['late_write_ok'] or not ab['late_write_ok']: continue
        r['off_s']=abs(a['off'][1]-ab['off'][1])
        for k in ('h1','h2'):
            y=r[k+'_sq']
            r[k+'_rms']=np.sqrt(y['net']/(y['end']-y['start']))
        r['equivalent']=bool(r['off_s']<=.0001 and r['initial_L']<=1e-4 and
            max(r[k] for k in ('h1','h2','rail','mid'))<=.001 and max(r[k+'_rms'] for k in ('h1','h2'))<=.0002
            and r['i12']<=2e-9 and r['leak']<=2.2e-10 and a['kick']<=.002)
    qa,qc=[x['integrals']['st_mh'] for x in (ab,cut)]
    ratio=qc['absolute']/qa['absolute'] if qa['absolute']>0 else None
    out['cut_ratio']=ratio
    out['isolation_current_ok']=bool(ratio is not None and ratio<=.01 and qc['absolute']<=1e-11
        and max(abs(qc['min']),abs(qc['max']))<=1e-9 and out['read_step_max_s']<=.000125000001
        and consistent(qa) and consistent(qc))
    ready=(report['por_ok'] and all(report['first_frame_gates'].values()) and not report['summary_overflow']
           and report['case']==d and not out['early_B'] and B['start'][0]>=SECOND and sharp(B['start'])
           and sharp(B['end']) and B['valid'] and A['valid'] and A['start'][1]>=.2
           and not any(e['start'][1]<=hi for e in events[late+'.p'][1:])
           and all(arms[k]['late_write_ok'] for k in WRITERS)
           and not any(ev and ev[0]['start'][1]<.2 for k,ev in events.items() if not k.endswith('tm_trip'))
           and all(e['dL_pre_abs_V']<.0001 for e in report['extrema'].values()))
    out['late_read']=YES if ready else NA
    out['isolation_eligible']=bool(ready and out['isolation_current_ok'] and
        all(a.get('write_diff',{}).get('equivalent') for a in (cut,res)))
    controls=[arms[k] for k in ('aonly','bonly','neither','cut')]
    out['silent_controls']=all(not a['q_high'] and max(abs(a['integrals']['L'][k]) for k in ('min','max'))<.001 for a in controls)
    one,two=ab['new_q'],res['new_q']
    match=bool(one and len(one)==len(two) and all(max(abs(x[0]-y[1]),abs(y[0]-x[1]))<=.0001 for x,y in zip(one,two)))
    out['restore_q_agreement']=match
    out['screen_for_review']=bool(out['isolation_eligible'] and match and out['silent_controls']
        and max(a['supply_diff'] for a in arms.values())<=.001
        and abs(ab['integrals']['L']['max']-res['integrals']['L']['max'])<=.001
        and all(a['read_tq']==YES and a['read_load']==YES and a['drive_peak']>=1e-9 and a['drive_load_order']==YES for a in (ab,res)))

def control_b_overlap(events,paired):
    late=PARENTS[TARGET][1]
    return any(ev['start'][0]<=paired[1] and (ev['end'] is None or ev['end'][1]>=paired[0])
               for ev in events.get(late+'.p',[]))

def score(cap,link,case,dest,paired=None):
    require(case in (TARGET,TARGET+'_ctrl') and (case!=TARGET or paired is None),'paired scope')
    dest.mkdir()
    dev=devices()
    report=dict(case=case,rows=0,channels={},supply={},por_faults={},tail_silent=True,external_necessity=NA)
    with gzip.open(dest/'events.jsonl.gz','xt') as f, tempfile.TemporaryFile(dir='/tmp') as rest:
        survey(cap.blocks(link),dev,report,Events(f),rest)
    windows=report['directions']={d:make_window(report,d,paired if d==TARGET else None) for d in PARENTS}
    # All-trace fallback is streamed, including when a control has no B.
    prev=None
    ranges=[]
    for out in windows.values():
        low,high=out['limits']
        if out['A']: low=min(low,out['A']['start'][1]-.010)
        ranges.append((low,high))
    if paired: ranges.append(paired)
    for data in cap.blocks(link,False,ranges):
        merged=data if prev is None else {k:np.r_[prev[k],x] for k,x in data.items()}
        b=Block(merged,dev)
        for d,out in windows.items():
            waves={a:b.arm(d+'_'+a) for a in ARMS}
            update_direction(out,d,b.t,b.v,waves,report,-1 if prev is None else prev['time'],dest)
        prev={k:x[-1] for k,x in data.items()}
    for d,out in windows.items():
        decide(out,d,report)
        for a in out['arms'].values():
            if 'off' not in a:
                for key in ('off_state','h2_gap_V','h2_change_V'): a.pop(key,None)
        for key in ('interaction','cut_loss','restore'):
            for k,entry in out['contrasts'][key].items():
                if k in AMP: entry['consistent']=consistent(entry)
        if paired and d==TARGET:
            out['control_B_in_matched_interval']=control_b_overlap(report['events'],paired)
    for side in STATIONS:
        report.setdefault('parents',{})[side]={k:report['events'].get(side+'.'+k,[]) for k in
            ('p','hold','col','neg.p','neg.hold','neg.col')}
    body=json.dumps(report,default=scalar,allow_nan=False,separators=(',',':'))
    save_new(dest/'SCORE.json',body.encode())
    return json.loads(body)
