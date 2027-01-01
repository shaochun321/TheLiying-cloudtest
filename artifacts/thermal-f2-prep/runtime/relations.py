"""Post-capture measurements only. No estimator is wired to a physical net."""
import numpy as np
from plan import ARMS

class Recovery:
    """q exit to the next q entry. A native interval belongs to its left state."""
    def __init__(self):
        self.open=None
        self.gaps=[]

    def add(self,t,q,vm,terms):
        edges=np.flatnonzero(q[1:]!=q[:-1])
        a=0
        for i in [*edges,len(t)-1]:
            if self.open is not None:
                # End at the first new-state sample, just like the Vm difference.
                end=min(i+1,len(t)-1)
                dt=np.diff(t[a:end+1])
                for name,x in terms.items():
                    self.open['charges_C'][name]+=float(np.dot(dt,.5*(x[a:end]+x[a+1:end+1])))
            if i==len(t)-1:
                return
            bracket=[float(t[i]),float(t[i+1])]
            a=i+1
            if q[i]:
                self.open=dict(exit_s=bracket,vm_start_V=float(vm[a]),charges_C=dict.fromkeys(terms,0.),
                               censored=True)
            elif self.open is not None:
                row=self.open
                net=sum(row['charges_C'].values())
                charge=1.5e-6*(float(vm[a])-row['vm_start_V'])
                row.update(next_s=bracket,net_C=net,delta_Cm_C=charge,residual_C=net-charge,
                           elapsed_s=float(t[a])-row['exit_s'][1],censored=False)
                self.gaps.append(row)
                self.open=None

    def result(self):
        return self.gaps+([self.open] if self.open is not None else [])

def project(ev, spans):
    """Exact switch-time representation with four independent bits, including simultaneous f/r."""
    intervals={r:spans(ev['cdw'+r+'_op_aq']) for r in ARMS}
    times={9.,40.7}
    for seq in intervals.values():
        for pair in seq:
            times.update(pair)
    times=sorted(times)
    states=[]
    for a,b in zip(times,times[1:]):
        bits=[int(any(lo<=(a+b)*.5<hi for lo,hi in intervals[r])) for r in ARMS]
        f,r,g,h=bits
        states.append(dict(start_s=a,end_s=b,holds=bits,x=r-f,y=g-h,active=sum(bits)))
    return dict(order=ARMS,states=states)

def compare(*cases):
    # This decision never suppresses a case or replaces the individual outcomes.
    valid=all(r['data_ok'] for r in cases)
    valid=valid and all(r.get('valid_parent_opportunity',True) for r in cases)
    codes={tuple(int(a['arms'][r]['p_count']>0) for r in ARMS) for a in cases}
    matched=len(codes)==len(cases) and all(r['directional_pair']=='OBSERVED' for r in cases)
    return dict(valid=valid,
        distinguishable_by_predeclared_address_pattern=(
            'OBSERVED' if matched else 'NOT OBSERVED') if valid else 'UNMEASURED',
        cases={p['case']:dict(ordered_arms=list(ARMS),
                entry_counts=[p['arms'][r]['p_count'] for r in ARMS],
                q_counts=[p['arms'][r]['q_count'] for r in ARMS],
                occupancies_s=[sum(b-a for a,b in p['arms'][r]['hold_s']) for r in ARMS],
                target_overlap=p['overlap']) for p in cases},
        same_write_causality='UNMEASURED',child_readout='UNMEASURED')
