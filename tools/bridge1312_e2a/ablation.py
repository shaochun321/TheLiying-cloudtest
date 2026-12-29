"""E2A. Measured event brackets and paired native-sample charge windows."""
import numpy as np
from bridge import OUT,read

CD='xcd.fr_full_cdw12f_'
MOS='n.xcd.nfr_full_cdw12f_'
CUT={'cut_sigma':['hsf_sw'],'cut_theta':['st_mp','kp'],'cut_shunt':['kh']}
NA='UNMEASURED'
OFFSETS=(.006230504,.025064613)
def valid(s,k):
    return [e for e in s['events'].get(k,[]) if e['valid']]

def resolved(e):
    return e and e[0] is not None and 0<e[1]-e[0]<=.000100000001

def compare_edge(a,b):
    if not resolved(a) or not resolved(b):return {'status':NA,'candidate':a,'reference':b}
    lo=max(0.,max(a[0],b[0])-min(a[1],b[1]))
    hi=max(a[1]-b[0],b[1]-a[0])
    return dict(min_s=lo,max_s=hi,status='PASS' if hi<=.0001 else ('FAIL' if lo>.0001 else NA))

def voltage(a,b):
    delta=a-b
    return dict(delta_V=delta,status='PASS' if abs(delta)<=.001 else 'FAIL')

def compare(s,base):
    case=s['case']
    marks={'cut_sigma':'sigma.f.full.hold','cut_theta':'theta.f.read','cut_shunt':'cd.f.q'}
    out={'anchor':marks[case],'parent_edges':{},'histories':{},'supply_full':{},'pre_window_supply':NA,
         'reference_limit':'Summary #318 lacks continuous rest/pre/read-end rails. Screens only.'}
    names=['l.hold','l.p','r.hold','r.p','sigma.f.full.hold','sigma.r.full.hold',
           'theta.f.ab.q','theta.f.read','theta.r.read']
    if case=='cut_shunt':names+=['cd.f.q']
    for k in names:
        a,b=valid(s,k),valid(base,k)
        out['parent_edges'][k]=dict(counts=[len(a),len(b)],count_equal=len(a)==len(b),
            pairs=[{side:compare_edge(x[side],y[side]) for side in ('start','end')} for x,y in zip(a,b)])
    for d in 'fr':
        left,right=[z['directions'][d]['snapshots'] for z in (s,base)]
        for label in sorted(set(left)|set(right)):
            key=d+'/'+label
            if label not in left or label not in right:
                out['histories'][key]=NA
                continue
            fields=['h1','h2','hc','hcb','hcg','hs']
            if d=='f' and case=='cut_sigma' and label not in ('r.hold.before','r.hold.after','sigma.f.full.hold.before'):
                fields.remove('hs')
            if case=='cut_shunt' and label=='cd.f.q.after':fields+=['vm','h','rec']
            out['histories'][key]={n:voltage(left[label]['V'][n],right[label]['V'][n]) for n in fields}
            if case=='cut_shunt' and label.startswith('cd.f.q.'):
                out['histories'][key]['sh1_A_pair']=[x[label]['drain_A']['sh1'] for x in (left,right)]
    out['edge_order']={}
    for role,run in [('reference',base),('candidate',s)]:
        order=sorted((e['start'][1],k,e['start']) for k in names for e in valid(run,k))
        out['edge_order'][role]=[dict(signal=k,start=a,separated=bool(resolved(a) and
            (not i or a[0]>order[i-1][0]))) for i,(_,k,a) in enumerate(order)]
    for k,a in s['supply'].items():
        out['supply_full'][k]={n+'_'+side:voltage(a[n][side],base['supply'][k][n][side])
            for n in ('rail','mid') for side in ('hi','lo')}
    return out

def classify(req,qs):
    result=dict(request=req,inside=[],already_high=[],ambiguous=[],outside=[])
    start,stop=req['start'],req['end']
    for q in qs:
        a,b=q['start'],q['end']
        if (b and start[0] is not None and b[1]<start[0]) or (stop and a[0] is not None and a[0]>stop[1]):
            kind='outside'
        elif a[1]<(start[0] or 0.) and (not b or b[0]>start[1]):
            kind='already_high'
        elif resolved(start) and resolved(stop) and resolved(a) and start[1]<a[0] and a[1]<stop[0]:
            kind='inside'
        else:kind='ambiguous'
        result[kind].append(q)
    result['certain_rises']=len(result['inside'])
    result['count']=None if result['ambiguous'] or result['already_high'] or not (resolved(start) and resolved(stop)) else len(result['inside'])
    return result

class Record:
    def __init__(self,s,dev,measure):
        self.s,self.dev,self.measure=s,dev,measure
        self.base=read(OUT/'E2_X_CDIR_STAGE/02_f/native/scores/SCORE.json')
        self.cut=CUT[s['case']]
        self.prev=None
        self.parents={k:valid(s,k) for k in ('sigma.f.full.hold','theta.f.read','cd.f.q')}
        self.anchor={'cut_sigma':'sigma.f.full.hold','cut_theta':'theta.f.read','cut_shunt':'hcg_high'}[s['case']]
        self.last_sign=None
        self.r={'reference_ordinal':318,'offset_s':OFFSETS,'isolation':{},'spans':{},
                'net_reversals':[],'requests':[],'paired':{},'recharge_min':None,
                'recharge_start_s':None,'causality':NA,'parent_comparison':compare(s,self.base)}
        req=valid(s,'theta.f.read')
        qs=valid(s,'cd.f.q')
        self.r['requests']=[classify(x,qs) for x in req]
        self.r['all_valid_q']=qs
        self.r['wrong_way_q']=valid(s,'cd.r.q')
        self.stop=qs[0]['end'] if qs else None
        self.read=req[0] if req else None
        self.end=None
        self.boundaries={}
        self.total={}
        self.r['checkpoints']={}
        self.r['local_windows']={}
        self.r['reference_partition_318']='E2_F_CONTRACT_319/E2_R_319_partition.csv'
        ref=valid(self.base,'theta.f.read')[0]
        if self.read and self.read['end'] and self.read['start'][0] is not None:
            self.end=self.read['end'][0]
            for i,label in enumerate(('before','after')):
                begin=self.read['start'][i]
                finish=begin+min(self.read['end'][i]-begin,ref['end'][i]-ref['start'][i])
                self.boundaries[label]=[begin,*[begin+x for x in OFFSETS if begin+x<finish],finish]
                self.r['paired'][label]=[{'target_s':x} for x in self.boundaries[label]]
        for k in self.cut:
            name=MOS+k
            a,b=[z['channels'][name] for z in (s,self.base)]
            self.r['isolation'][k]=dict(pins=dev[name][1],peak_A=a['peak_A'],reverse_rows=a['reverse'],
                abs_C=a['injected_C']['absolute'],vgs_V=[a['vgs_min'],a['vgs_max']],vgd_V=a['vgd'],
                full_peak_ratio=a['peak_A']/b['peak_A'],full_abs_ratio=a['injected_C']['absolute']/b['injected_C']['absolute'])
    def transitions(self,name,t,mask):
        spans=self.r['spans'].setdefault(name,[])
        prev=bool(spans and spans[-1]['end'] is None)
        for i in np.flatnonzero(np.diff(np.r_[prev,mask])):
            edge=[t[i-1] if i else self.prev,t[i]]
            if mask[i]:spans.append(dict(start=edge,end=None))
            else:
                r=spans[-1]
                r['end']=edge
                r['duration_min_s']=edge[0]-r['start'][1]
                r['duration_max_s']=edge[1]-r['start'][0] if r['start'][0] is not None else None
    def windows(self,b,x):
        t=b.t
        v=b.v
        markers=dict(self.parents,**self.r['spans'])
        requests=markers['theta.f.read']
        anchors=markers[self.anchor]
        masks={'rest':(t>=.1)&(t<.2)}
        if not anchors:
            masks['to_intervention_or_end']=t>=0
        else:
            masks['to_intervention_or_end']=t<anchors[0]['start'][1]
        if requests:
            req=requests[0]
            masks['read']=(t>=req['start'][1])&(t<(req['end'][1] if req['end'] else np.inf))
        values={d+'_'+k:v('xcd.fr_full_cdw12'+d+'_'+k) for d in 'fr' for k in
                ('hs','hc','hcb','hcg','kx','vm','h','rec','hsf_h1','hsf_sd')}
        values.update({k:v(k) for k in ('h1_f_ab','h2_f_ab','tf_aq','sf_aqb','rest_cd','rail_cd','mid_cd',
            'rail_full','mid_full','rail_f_ab','mid_f_ab')})
        for name,mask in masks.items():
            if not mask.any():continue
            w=self.r['local_windows'].setdefault(name,dict(V={},A={}))
            for k,vec in values.items():
                lo,hi=w['V'].get(k,(np.inf,-np.inf))
                w['V'][k]=[min(lo,vec[mask].min()),max(hi,vec[mask].max())]
            for k,vec in x.items():self.measure(w['A'].setdefault(k,{}),t[mask],vec[mask])
        # These events have already been collected in the complete first pass.
        for name,events in self.parents.items():
            for j,event in enumerate(events):
                for edge in ('start','end'):
                    for side,time in zip(('before','after'),event[edge] or []):
                        if time is not None and t[0]<=time<=t[-1]:
                            ix=t.searchsorted(time)
                            key=f'{name}.{j}.{edge}.{side}'
                            self.r['checkpoints'][key]=dict(t=time,V={k:a[ix] for k,a in values.items()},
                                                          A={k:a[ix] for k,a in x.items()})
    def observe(self,b):
        t=b.t
        v=lambda n:b.v(CD+n)
        I=lambda n:b.id[MOS+n]
        vm=v('vm')
        h=v('h')
        for k in self.cut:
            for a in (1e-9,1e-6):self.transitions(k+' > '+str(a)+' A',t,abs(I(k))>a)
        self.transitions('hcg_high',t,v('hcg')>=.5*b.v('rail_cd'))
        self.transitions('kh_kp_sink',t,(I('kh')<-1e-9)&(I('kp')<-1e-9))
        x={k:I(k) for k in ('rm_mo','kh','dis','sh1','porm')}
        x['return']=-(vm-b.v('rest_cd'))/1e6
        net=x['net']=sum(x.values())
        x.update(kp=I('kp'),st_mp=I('st_mp'),st_mh=I('st_mh'),sh2=I('sh2'),hsf_sw=I('hsf_sw'),
            write=(v('hsf_sd')-v('hsf_h1'))/1e5,exchange=(v('hsf_h1')-v('hs'))/1e6,leak=v('hs')/4.7e6)
        self.windows(b,x)
        for k in ('write','exchange','leak'):
            self.measure(self.r.setdefault('history_C',{}).setdefault(k,{}),t,x[k])
        if self.stop and t[-1]>=self.stop[1]:
            i=t.searchsorted(self.stop[1])
            if t[i]==self.stop[1]:
                self.r['exit_h_minus_vm_V']=h[i]-vm[i]
            nz=np.flatnonzero(net[i:]!=0)+i
            if len(nz):
                sgn=np.sign(net[nz])
                prev=self.last_sign
                flips=np.flatnonzero(np.diff(np.r_[prev[0] if prev else sgn[0],sgn]))
                for j in flips:
                    m=nz[j]
                    lo=t[nz[j-1]] if j else prev[1]
                    self.r['net_reversals'].append(dict(direction='-+' if sgn[j]>0 else '+-',edge=[lo,t[m]],
                        in_first_request=self.end is not None and self.read['start'][1]<=lo and t[m]<=self.end,
                        A=net[m],h_V=h[m],vm_V=vm[m]))
                    if sgn[j]>0 and self.r['recharge_start_s'] is None:self.r['recharge_start_s']=t[m]
                self.last_sign=sgn[-1],t[nz[-1]]
            start=self.r['recharge_start_s']
            if start is not None and self.end is not None and self.read['start'][1]<self.stop[1]<=self.end:
                ix=np.flatnonzero((t>=start)&(t<=self.end))
                if len(ix):
                    j=ix[np.argmin((h-vm)[ix])]
                    old=self.r['recharge_min']
                    if old is None or h[j]-vm[j]<old['V']:self.r['recharge_min']=dict(V=h[j]-vm[j],t=t[j])
        if self.boundaries:
            self.charge(t,vm,x)
        self.prev=t[-1]
    def charge(self,t,vm,x):
        # Cumulative native left, right and |I| trapezoids. Keep only the two
        # actual samples enclosing each reference offset, including block seams.
        a=np.array(list(x.values())).T
        if self.prev is not None:
            t=np.r_[self.prev,t];vm=np.r_[self.last_vm,vm];a=np.vstack([self.last_a,a])
        dt=np.diff(t)[:,None]
        sums=np.stack([a[:-1]*dt,a[1:]*dt,(abs(a[:-1])+abs(a[1:]))*(dt/2)],axis=2)
        start=self.total.get('value',np.zeros((a.shape[1],3)))
        pref=np.concatenate([start[None],sums]).cumsum(axis=0)
        self.total['value']=pref[-1].copy()
        self.last_vm=vm[-1];self.last_a=a[-1].copy()
        self.names=list(x)
        for items in self.r['paired'].values():
            for e in items:
                stamp=e['target_s']
                if t[0]<=stamp<=t[-1]:
                    j=t.searchsorted(stamp)
                    for key,m in [('lo',j if t[j]==stamp else j-1),('hi',j)]:
                        e[key]=dict(t=t[m],vm=vm[m],values=pref[m].copy())
    def finish(self):
        marks=self.r['spans']
        if self.read:
            for k in ('hcg_high','kh_kp_sink'):
                for span in marks[k]:
                    a,b=span['start'],self.read['start']
                    if a[0] is not None and b[0] is not None:
                        span['from_request_s']=[a[0]-b[1],a[1]-b[0]]
        self.r['intervention_anchor']=self.anchor
        self.r['anchor_present']=bool((self.parents|marks)[self.anchor])
        comparison=self.r['parent_comparison']
        comparison['before_read_extrema']={}
        for d in 'fr':
            w,ref=[r['directions'][d]['windows'].get('before_read') for r in (self.s,self.base)]
            if w and ref:
                for k in ('hs','hc','hcb','hcg','h1','h2'):
                    if self.s['case']=='cut_sigma' and d=='f' and k=='hs':continue
                    comparison['before_read_extrema'][d+'.'+k]={side:voltage(w['V'][k][side],ref['V'][k][side])
                                                               for side in ('lo','hi')}
        for label,items in list(self.r['paired'].items()):
            results=[]
            for a,b in zip(items,items[1:]):
                for left in ('lo','hi'):
                    for right in ('lo','hi'):
                        if left not in a or right not in b:continue
                        u,v=a[left],b[right]
                        if v['t']<=u['t']:continue
                        channels={}
                        for k,(l,r,ab) in zip(self.names,v['values']-u['values']):
                            channels[k]=dict(left_C=l,right_C=r,net_C=(l+r)/2,abs_C=ab,
                                             consistent=abs(l-r)<=max(1e-11,.01*ab))
                        results.append(dict(limits=[a['target_s'],b['target_s']],sides=[left,right],
                            actual_s=[u['t'],v['t']],integrals=channels,
                            residual_C=75e-9*(v['vm']-u['vm'])-channels['net']['net_C']))
            self.r['paired'][label]=dict(boundaries=[e['target_s'] for e in items],segments=results)
        return self.r
