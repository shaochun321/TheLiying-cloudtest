"""Small synthetic archive fixtures only. No native process, network or historical writes."""
import csv, hashlib, json, os, resource, shutil, tempfile
from pathlib import Path
from types import SimpleNamespace
import numpy as np
import bridge as br
import score, gate, channel, production as prod

def used(folder):
    return sum(p.stat().st_blocks*512 for p in (folder,*folder.rglob('*')) if not p.is_symlink())

def header(cols,n):
    text=f'Title: synthetic offline\nPlotname: Transient Analysis\nFlags: real\nNo. Variables: {len(cols)}\nNo. Points: {n:<10}\nVariables:\n'
    text+=''.join(f'\t{i}\t{name}\t{unit}\n' for i,(name,unit) in enumerate(cols.items()))
    return (text+'Binary:\n').encode()

class Local:
    def __init__(self,binding,root):
        self.binding=binding
        self.root=root
        self.keys=[binding['prefix']+f'block-{i:06}.bin' for i in range(channel.SLOTS)]
        self.gets=0
    def put_verified(self,i,obj):
        key=self.keys[i]
        br.save_new(self.root/Path(key).name,obj)
        return key,(self.root/Path(key).name).read_bytes()
    def fetch(self,i,key,expected):
        assert self.keys[i]==key
        self.gets+=1
        data=(self.root/Path(key).name).read_bytes()
        assert br.meta(data)==expected
        return data
    def transfer(self,key,expected,data=None):
        path=self.root/Path(key).name
        if data is not None: br.save_new(path,data)
        assert br.meta(path.read_bytes())==expected
        return path.read_bytes()

def make(t,ctrl):
    cols=gate.spec(br.SOURCE)
    x={k:np.zeros_like(t) for k in cols}
    x['time']=t
    def put(n,y): x['v('+n+')'][:]=y
    for s in (*score.STATIONS,*score.TAGS):
        station=s.startswith('xy_')
        for k,y in [('rail',3),('rest',1),('mid',1.5),('thr',15/13)]:
            put(s+'_'+k if station else k+'_'+s,y)
        if station:
            stem='xg_'+s+'.reverse_'
            put(stem+'iref_n',1)
            put(stem+'front_n_op_aqb',3)
            put(s+'_aqb',3)
        else:
            stem='xbias_'+s+'.reverse_'
            put('iref_'+s,1)
            put('load_'+s,1.5)
            put('xtheta_'+s+'.reverse_full_pn_op_aqb',3)
        put(stem+'por_ok',3)
    write=(t>=3.02)&(t<3.25)
    put('xy_xminus_aqb',3.*~write)
    put('xy_xminus_p',3.*((t>=3.015)&(t<3.025)))
    if not ctrl: put('xy_xplus_p',3.*((t>=3.44)&(t<3.45)))
    for k in score.WRITERS:
        tag='r_'+k
        put('xtheta_'+tag+'.reverse_full_hp_sd',.02*write)
        x['i(@n.xtheta_'+tag+'.nreverse_full_hp_sw[id])'][:]=2e-7*write
        if not ctrl and k!='cut':
            put('xtheta_'+tag+'.reverse_full_pn_mi',.3)
            put('tq_'+tag,3.*((t>=3.445)&(t<3.446)))
            read=(t>=3.441)&(t<3.449)
            put('load_'+tag,1.5+.02*((t>=3.447)&(t<3.449)))
            for dev in ('st_mh','st_mp','drive_cp'):
                x['i(@n.xtheta_'+tag+'.nreverse_full_pn_'+dev+'[id])'][:]=2e-7*(read & (t>=3.446) if dev=='drive_cp' else read)
    for i,k in enumerate(name for name in cols if name.startswith('i(v')):
        x[k][:]=(i+1)*1e-8*np.sin(7*t)
    return np.column_stack(list(x.values()))

def run(ctrl,paired):
    case='r_ctrl' if ctrl else 'r'
    # Row 1920 crosses B; A write plateau straddles the previous block.
    t=np.r_[np.linspace(0,3.019,700),np.arange(3.019,3.025,.00005)[1:],
            np.linspace(3.026,3.24995,131)]
    t=np.r_[t,np.linspace(3.25,3.252,21),np.linspace(3.253,3.429,1920-len(t)-21-219),
            3.44+np.arange(-219,801)*.00005,np.linspace(3.49,5.,321)]
    assert np.all(np.diff(t)>0) and t[1920]==3.44
    cols=gate.spec(br.SOURCE)
    with tempfile.TemporaryDirectory(dir=br.HERE) as work, tempfile.TemporaryDirectory(dir='/tmp',prefix='bridge1013-r-') as tmp:
        parent=Path(work)/channel.FOLDERS[int(ctrl)]
        parent.mkdir()
        job=parent/'native'
        job.mkdir()
        shutil.copyfile(br.SOURCE/'Z_THETA_observations.csv',job/'Z_THETA_observations.csv')
        raw=job/'accepted.raw'
        raw.symlink_to(Path(tmp)/'accepted.raw')
        raw.touch()
        link=Local(prod.binding(case,'SYNTHETIC'),Path(tmp))
        step=np.empty(len(t)-1,dtype=[('t','<f8'),('dt','<f8'),('order','u1')])
        step['t'],step['dt'],step['order']=t[1:],np.diff(t),1
        br.save_new(job/'accepted_order.bin',step.tobytes())
        box=br.Outbox(job/'archive',link.binding,32*br.MiB)
        cap=br.Capture1013(job,raw,box)
        first=make(t[:1],ctrl)
        op=header(dict(list(cols.items())[1:]),1)+first[0,1:].tobytes()
        br.save_new(job/'READY_OP.raw',op)
        op=gate.check(job)
        assert len(op['gates'])==152 and all(op['gates'].values())
        br.save_new(job/'OP_CHECK.json',op)
        h=header(cols,len(t))
        expected=hashlib.sha256(h)
        with raw.open('wb',buffering=0) as f:
            f.write(header(cols,0)[:-5])
            assert cap.poll() is None and cap.initial is None
            f.write(header(cols,0)[-5:])
            for i in range(0,len(t),br.ROWS):
                payload=make(t[i:i+br.ROWS],ctrl).tobytes()
                expected.update(payload)
                f.write(payload)
                cap.poll()
            f.seek(0)
            f.write(h)
        assert cap.done>=br.ROWS
        assert cap.poll(True)=='COMPLETE'
        queue=box.used()
        box.send(link)
        assert box.seal()
        br.save_new(cap.path/'CLOSED.json',dict(rows=len(t),synthetic=True))
        result=score.score(cap,link,case,job/'scores',paired)
        rawid=br.read(cap.path/'REBUILT.json')
        assert rawid['accepted_order_rows']==len(t)-1 and rawid['accepted_order_time_verified']
        assert expected.hexdigest()==rawid['reconstructed_raw_sha256']
        assert result['rows']==len(t) and result['tail_silent'] and result['por_ok']
        assert len(result['channels'])==130 and len(result['supply'])==14
        assert link.gets==2*len(box.records)
        out=result['directions']['r']
        assert result['directions']['f']['matched_control'] is None
        assert 'control_B_in_matched_interval' not in result['directions']['f']
        assert out['A'] and out['matched_control']==paired
        if not ctrl:
            assert out['B']['start']==list(t[1919:1921])
            assert out['late_read']==score.YES and out['isolation_eligible'] and out['screen_for_review'],out['arms']['ab'].get('plateau')
            assert np.isclose(out['arms']['ab']['integrals']['st_mh']['net'],-1.6e-9,atol=1e-20,rtol=0.)
            assert out['contrasts']['interaction']['L']['max']>.019
        else:
            assert out['control_B_in_matched_interval'] is False
            event=dict(start=[3.44,3.44005],end=[3.45,3.45005])
            assert score.control_b_overlap({'xy_xplus.p':[event]},paired)
            assert not score.control_b_overlap({'xy_xminus.p':[event]},paired)
            assert not out['B'] and out['late_read']==score.NA and out['matched']['ab']['L']['max']==0
            assert out['arms']['ab']['integrals']['tm']['rows']==len(t)
        err=0.
        for i,k in enumerate(x for x in cols if x.startswith('i(v')):
            y=(i+1)*1e-8*np.sin(7*t)
            err=max(err,abs(result['supply'][k]['net']-np.trapezoid(y,t)))
        assert err<1e-19
        # Local archive only. Do not write a synthetic STARTS ledger.
        prod.publish(job,link,include_runtime=False)
        meta=br.read(parent/'META_VERIFIED.json')
        assert meta['index']['verified']
        br.save_new(parent/'VERIFIED.json',dict(index=meta['index'],raw=rawid,synthetic=True,
            ordinal=prod.FIRST+int(ctrl),experiment='D4_Z_THETA_G270_'+case,freeze='SYNTHETIC',
            score_sha=prod.sha(job/'scores/SCORE.json')))
        prod.handoff(parent,result,'SYNTHETIC')
        from unittest.mock import patch
        with patch.object(prod,'HERE',Path(work)):
            prod.compact(job)
        assert not (cap.path/'receipts.jsonl').exists() and (cap.path/'receipts.jsonl.zst').exists()
        assert br.read(parent/'HANDOFF.json')['direction']=='r'
        anchor=None if ctrl else prod.paired_window(parent,'SYNTHETIC')
        if not ctrl: assert anchor==out['window_s']
        data=dict(direction='r',late_read=out['late_read'],main_anchor_s=anchor,matched_control_s=paired,
            mirror_B_check='PASS' if ctrl else 'NOT_APPLICABLE',metadata_verified=True,
            handoff_direction='r',cross_block_id_charge_checked=not ctrl,order_times_verified=len(t)-1,local_zstd_verified=True,fixture=case,rows=len(t),block_rows=[r['rows'] for r in box.records],
            reconstructed_sha256=expected.hexdigest(),two_pass_reads=link.gets,queue_bytes=queue,
            persistent_fixture_bytes=used(parent),scores_bytes=used(job/'scores'),
            rest_tmp_bytes=result['rest_bytes'],max_supply_integration_error_C=err,
            disk_free_after_fixture=shutil.disk_usage(work).free)
        return data,anchor

def offline_only(event,args):
    if event in ('socket.connect','socket.getaddrinfo','subprocess.Popen','os.system'):
        raise RuntimeError('offline boundary')

def verify():
    assert prod.CASES==('r','r_ctrl') and channel.FOLDERS==('01_r','02_r_ctrl')
    assert prod.FIRST==315 and br.HERE.name=='Z_THETA_BATCH2'
    assert score.TARGET=='r' and score.PARENTS['r']==('xy_xminus','xy_xplus')
    rng=np.random.default_rng(312)
    random=rng.normal(size=(br.ROWS,br.NV))
    random[:,0]=np.arange(br.ROWS)
    data=random.tobytes()
    obj,rec,_=br.pack(data,0,10**11)
    assert br.decode(obj,rec)[0]==data
    disk_bound=br.bound(960,32768)
    assert len(obj)<disk_bound<=8_000_000
    del random,data,obj
    with tempfile.TemporaryFile(dir='/tmp') as tmp:
        x=rng.normal(size=(16432,4))
        x[:1024,1]=0
        x.tofile(tmp)
        assert np.array_equal(list(score.exact_medians(tmp,list('abcd')).values()),np.median(x,axis=0))
    binding=prod.binding('r','fixture')
    prefix=binding['prefix']
    a=SimpleNamespace(binding=binding,keys=[prefix+f'block-{j:06}.bin' for j in range(2048)])
    b=SimpleNamespace(binding=binding,keys=a.keys+channel.extension(prefix,2048,3072))
    prod.replacement_ok(a,a,False)
    prod.replacement_ok(a,b,True)
    try: prod.replacement_ok(b,a,True)
    except ValueError: pass
    else: raise AssertionError('unsafe shrink')
    main,paired=run(False,None)
    ctrl,_=run(True,paired)
    return dict(status='PASS',scope='SYNTHETIC_OFFLINE_ONLY',native_starts=0,cos_requests=0,
        slots='in-memory prefix checks only',fixtures=[main,ctrl],worst_object_bytes=disk_bound,
        column_count=br.NV,OP_candidates=152,channels=130,rest_median='exact',
        peak_process_KiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
if __name__=='__main__':
    import sys
    sys.addaudithook(offline_only)
    print(json.dumps(verify(),indent=2))
