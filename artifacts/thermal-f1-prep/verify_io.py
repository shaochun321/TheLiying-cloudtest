"""Small F1-only integration fixture. No subprocess, network or historical writes."""
from pathlib import Path
import tempfile, hashlib, shutil
import numpy as np
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent/'runtime'))
import bridge as br
import channel
import production as prod
import score
import series
from plan import CASES, EARLY, TARGETS, END, SLOTS
from bridge import require

def header(spec,n,kind='Transient Analysis'):
    text=f'Title: F1 fixture\nPlotname: {kind}\nFlags: real\nNo. Variables: {len(spec)}\nNo. Points: {n:<10}\nVariables:\n'
    text+=''.join(f'\t{i}\t{k}\t{v}\n' for i,(k,v) in enumerate(spec.items()))
    return (text+'Binary:\n').encode()

class Local:
    def __init__(self,binding):
        self.binding=binding
        self.blobs={}
        self.gets=0
    def put_verified(self,i,obj):
        key=self.binding['prefix']+f'block-{i:06}.bin'
        require(i==len(self.blobs),'duplicate')
        self.blobs[i]=(key,bytes(obj))
        return self.blobs[i]
    def fetch(self,i,key,expected):
        k,b=self.blobs[i]
        require(key==k and br.meta(b)==expected,'wrong local object')
        self.gets+=1
        return b

def fixture(spec,case):
    # Artificial digital vectors for parser and timing checks only.
    t=np.linspace(0,END,3*br.ROWS+17)
    m=np.zeros((len(t),len(spec)),dtype='<f8')
    data=dict(zip(spec,m.T))
    data['time'][:]=t
    def v(k,x):
        data[f'v({k})'][:]=x
    rail=(t>0)*3.
    for name in spec:
        if name.endswith(('_aqb)','_qb)')):
            data[name][:]=rail
    for name,f in dict(vsrc=1,vdd=1,vmid=.5,vrest=1/3,vthe=18/38,vthr=5/13,
                       por_ok=1,iref_n=.3,ilim_n=.3,istep_n=.3,load_pos=.5,load_neg=.5).items():
        v(name,rail*f)
    for k in '123':
        for n in ('te','tp','tn'):
            v('s'+k+'_'+n,18.5)
        t0=12 if k in EARLY[case] else 15
        q=rail*((t>=t0)&(t<t0+.2))
        v('gw'+k+'_col_q',q)
        v('gw'+k+'_col_qb',rail-q)
        v('gw'+k+'_op_aq',rail*((t>=t0)&(t<18)))
        for j in range(1,11):
            v(f'gw{k}_e{j}_q',q)
    for r in TARGETS[case]:
        v('sgw'+r+'_q',rail*((t>=13)&(t<13.2)))
        v('thw'+r+'_q',rail*((t>=15.1)&(t<15.3)))
        v('cdw'+r+'_q',rail*(((t>=15.4)&(t<15.5))|((t>=16)&(t<16.1))))
        v('cdw'+r+'_op_p',rail*((t>=15.4)&(t<15.6)))
        on=(t>=15.4)&(t<17.)
        v('cdw'+r+'_op_aq',rail*on)
        v('cdw'+r+'_op_aqb',rail*(~on))
        data['i(@nagw'+r+'_cp[id])'][:]=on*1.e-6
        v('load_'+('pos' if r[-1]=='f' else 'neg'),.5*rail+.102*on)
    return t,m

def one(case,root):
    job=root/case
    job.mkdir()
    with tempfile.TemporaryDirectory(prefix='bridge-f1-',dir='/tmp') as td:
        raw=job/'accepted.raw'
        raw.symlink_to(Path(td)/'accepted.raw')
        raw.touch()
        shutil.copyfile(br.SOURCE/'observations.csv',job/'observations.csv')
        spec=br.gate.spec(job)
        t,m=fixture(spec,case)
        h=header(spec,len(t))
        op_header=header(dict(list(spec.items())[1:]),1,'Operating Point')
        (job/'READY_OP.raw').write_bytes(op_header+m[0,1:].tobytes())
        op=br.gate.check(job)
        require(all(op['gates'].values()),'cold check')
        br.save_new(job/'OP_CHECK.json',op)
        seq=np.zeros(len(t)-1,dtype=[('t','<f8'),('step','<f8'),('order','u1')])
        seq['t'],seq['step'],seq['order']=t[1:],np.diff(t),1
        seq.tofile(job/'accepted_order.bin')
        ident=prod.binding(case,'LOCAL_FIXTURE')
        receiver=Local(ident)
        box=br.Outbox(job/'archive',ident,32*br.MiB)
        cap=br.CaptureF1(job,raw,box)
        initial=header(spec,0)
        raw.write_bytes(initial[:100])
        cap.poll()
        require(cap.initial is None,'partial header')
        with raw.open('ab') as f:
            f.write(initial[100:])
            f.write(m.tobytes())
        cap.poll()
        require(cap.done==br.ROWS and cap.warm_checked,'precommit')
        require(not any(raw.read_bytes()[len(h)+8192:len(h)+12288]),'hole punch')
        with raw.open('r+b') as f:
            f.write(h)
        box.send(receiver)
        require(cap.poll(True)=='COMPLETE' and box.seal(),'archive')
        br.save_new(box.path/'CLOSED.json',dict(rows=len(t)))
        result=score.score(cap,receiver,case,job/'scores')
        x=br.read(job/'scores/PAIR.json')
        recovery=br.read(job/'scores/RELATIONS.json')['recovery']
        expected=hashlib.sha256(h+m.tobytes()).hexdigest()
        require(br.read(box.path/'REBUILT.json')['reconstructed_raw_sha256']==expected,'byte mismatch')
        require(x['directional_pair']==score.YES and x['overlap']['shared_fraction']==1,'direction and overlap')
        require(x['local_recovery']==score.YES and x['same_write_causality']==score.NA,'scope')
        for r in TARGETS[case]:
            require([e['censored'] for e in recovery[r]]==[False,True],'recovery censoring')
        require(len(result['channels'])==238 and receiver.gets==8 and box.used()==0,'bounded replay')
        return dict(rows=len(t),blocks=len(receiver.blobs),gets=receiver.gets,sha256=expected,
                    channels=len(result['channels']),partial_header=True,warm_checked=True),x

def verify():
    require(series.STAGE==prod.HERE==br.HERE,'stage path')
    require([channel.policy(403,None),channel.policy(502,None),channel.policy(403,'AccessDenied')]
           ==['proxy','temporary','review'],'error classification')
    require(len(channel.extension(channel.PREFIX+CASES[0]+'/',SLOTS,SLOTS+1024))==1024,'extension')
    require(score.overlap([],[])['shared_fraction'] is None,'undefined silent pair')
    require(score.overlap([(10,11)],[(12,13)])['shared_fraction']==0,'disjoint')
    # Known 1 A over a 3 s inter-event gap crossing a block boundary.
    rec=score.Recovery()
    for lo,hi in [(0,3),(2,5)]:
        t=np.arange(lo,hi,dtype=float)
        rec.add(t,(t==0)|(t==4),t/1.5e-6,{'input':np.ones_like(t)})
    g,=rec.result()
    require(g['elapsed_s']==3 and g['net_C']==3 and abs(g['residual_C'])<1e-12,'gap integration')
    result={'gap_integration':'aligned with Vm endpoints','scope':'synthetic parser + local roundtrip only','network':False,'native_starts':0}
    original=br.HERE
    try:
        with tempfile.TemporaryDirectory(dir=br.OUT if br.OUT.is_dir() else None,prefix='f1-local-') as td:
            br.HERE=Path(td)
            pairs=[]
            for case in CASES:
                result[case],x=one(case,br.HERE)
                pairs.append(x)
            require(score.compare(*pairs)['distinguishable_by_predeclared_address_pattern']==score.YES,'compare')
    finally:
        br.HERE=original
    return result

if __name__=='__main__':
    print(verify())
