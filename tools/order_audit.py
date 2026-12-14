"""Reconstruct charge by forward recursion using the logged order and native step."""
import sys
import numpy as np
from tools.order_pair import D,old,read,save,sha,jobs
from reconstruction.native_archive import restore, load_raw
from reconstruction.stone_score import evaluate
from tools.b1_capture import Capture
sys.path.insert(0,str(D))
from review209 import parse_witness,decimal
from decimal import localcontext
def audit(n,b,lo,hi):
    d=D/f'run-{n}'
    p=d/'accepted.raw'
    v=load_raw(p)
    t=v['time']
    a=old/f'run-{b}'/'archive'
    ref=restore(a,a/'native-columns.zstpack')
    same=set(ref)==set(v) and all(v[k].tobytes()==ref[k].tobytes() for k in v)
    score=evaluate(d,p)
    save(d/'SCORE.json',score)
    o=np.fromfile(d/'accepted_order.bin',dtype=[('t','<f8'),('h','<f8'),('k','u1')])
    assert np.array_equal(o['t'],t[1:]) and set(o['k'])<={1,2} and o['k'][0]==1
    meta,counts,acc=parse_witness(d/'target_rows.tsv')
    sel=np.flatnonzero((t>=lo)&(t<=hi))
    assert np.array_equal(t[sel],[u['time'] for u in acc])
    out=dict(run=n,reference=b,data_identical=same,rows=len(t),columns=len(v),order1=int(sum(o['k']==1)),order2=int(sum(o['k']==2)),observed_steps=len(acc),trace_counts=counts,full_independent_KCL='UNMEASURED',membranes={})
    for node,name in meta['nodes'].items():
        s=name.split('_')[1]
        vm=v['v('+name+')']
        currents=[v['i(@c.xs_edge.'+x+'[i])'] for x in ('creverse_full_sgw12'+s+'_cm','cpar_reverse_full_sgw12'+s+'_vm')]
        i=sum(c.astype(np.longdouble) for c in currents)
        q=vm.astype(np.longdouble)*(np.longdouble(5e-9)+np.longdouble(5e-14))
        h=o['h'].astype(np.longdouble)
        ratio=np.r_[np.longdouble(0),h[1:]/h[:-1]]
        r=np.where(o['k']==2,ratio,0)
        alpha=(1+2*r)/(1+r)
        beta=r*r/(1+r)
        delta=np.longdouble(0)
        rec=np.empty_like(q);rec[0]=q[0]
        for j in range(len(h)):
            delta=(h[j]*i[j+1]+beta[j]*delta)/alpha[j]
            rec[j+1]=rec[j]+delta
        direct=[q[sel[0]-2],q[sel[0]-1]]
        residual=[]; rel=[]; coefs=[]; capdiff=[]
        for j,u in zip(sel,acc,strict=True):
            row=u['rows'][node]
            assert u['raw'][node]==vm[j] and o['k'][j-1]==u['order'] and o['h'][j-1]==u['step']
            caps=row['caps']
            assert len(caps)==2
            for key,cap in caps.items():
                assert cap['order']==u['order'] and cap['ccap']==v['i(@'+key+'[i])'][j]
                capdiff.append(abs(cap['q0']-cap['C']*vm[j]))
            coeff=np.array([cap['a'+str(z)] for z in range(u['order']+1)],dtype=np.longdouble)
            model=np.array([alpha[j-1],-1-r[j-1],beta[j-1]])[:len(coeff)]
            coefs.append(max(abs(coeff*h[j-1]-model)))
            direct.append((i[j]-sum(coeff[z]*direct[-z] for z in range(1,len(coeff))))/coeff[0])
            with localcontext() as ctx:
                ctx.prec=60
                terms=[decimal(a)*decimal(x) for a,x in row['terms'].values()]+[-decimal(row['rhs'])]
                residual.append(abs(sum(terms)));rel.append(residual[-1]/sum(map(abs,terms)))
        win={}
        for w,(l,end,_) in read(d/'BUILD.json')['windows'].items():
            idx=np.flatnonzero((t>=l)&(t<end))
            err=(rec-q)[idx]
            win[w]=dict(trap_pC=score['windows'][w][s]['charge']['error_C']*1e12,gear_endpoint_pC=float(abs(err[-1]-err[0])*1e12))
        out['membranes'][s]=dict(max_full_recursive_pC=float(max(abs(rec-q))*1e12),local_recorded_coeff_recursive_peak_pC=float(max(abs(np.array(direct[2:])-q[sel]))*1e12),peak_scaled_coefficient_difference=float(max(coefs)),peak_assembly_charge_difference_C=float(max(capdiff)),matrix_peak_A=float(max(residual)),matrix_peak_relative=float(max(rel)),windows=win)
    from reconstruction.b1_score import rising
    out['reference_rows']=len(ref['time'])
    out['comparison']={}
    for side in 'fr':
        on,prev=[rising(z,'sigma_'+side+'_q','relation_rail') for z in [v,ref]]
        out['comparison'][side]=dict(spikes=len(on),reference_spikes=len(prev),max_shift_us=float(max(np.abs(on-prev),default=0)*1e6) if len(on)==len(prev) else None)
    if not (d/'archive').exists():save(d/'RAW_IDENTITY.json',Capture(p,d/'archive',0).finish())
    save(d/'GEAR_AUDIT.json',out)
    print(n,same,out['order1'],out['order2'],len(sel),out['membranes']['f'])
if __name__=='__main__':
    if not __debug__:raise SystemExit()
    for j in jobs:audit(*j)
