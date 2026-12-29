"""One bounded offline integration check. Local fake receiver. No startup or network."""
import hashlib, tempfile, shutil, json, os, sys
from pathlib import Path
import numpy as np
import bridge as br
import production as prod
import channel, score
from bridge import gate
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


def make(t):
    x={n:np.zeros_like(t) for n in gate.spec(br.SOURCE)}
    x['time']=t
    def V(k,y): x['v('+k+')'][:]=y
    for _,n,test,ref in gate.gates():
        V(n,{'2.90..3.01':3,'low':0,'high':3,'rest':1,'mid':1.5,'thr':15/13,'bias':1,'load':1.5}[test])
    for d in 'fr':
        V('xcd.fr_full_cdw12'+d+'_vm',1)
        V('xcd.fr_full_cdw12'+d+'_h',1.2)
        for k in ('full','open','restored'): V('pb_'+d+'_'+k,3)
    for k in ('full','open','restored'):
        for name in ('plus','minus','div'): V(name+'_'+k,1.5)
    for n in score.STATION.values(): V('xg_'+n+'.reverse_front_n_op_aqb',3)
    active=(t>=3.01)&(t<3.14)
    V('xy_xplus_aqb',3.*~active)
    V('sf_aqb',3.*~active)
    V('xy_xplus_hist',.1*active)
    V('plus_full',1.5+.04*active)
    V('div_full',1.5+.03*active)
    x['i(@n.xs_full.nreverse_full_spwi1_cp[id])'][:]=2e-7*active
    read=(t>=3.44)&(t<3.52)
    V('tf_aq',3.*read)
    V('xcd.fr_full_cdw12f_q',3.*((t>=3.45)&(t<3.46)))
    V('xcd.fr_full_load_pos',1.5+.105*((t>=3.455)&(t<3.49)))
    for n in x:
        if n.startswith('i(v.'):x[n][:]=t*1e-8
    return np.column_stack(list(x.values()))

def run():
    assert br.bound(656,32768)==7877060
    assert channel.batch_keys()==prod.KEYS.read_text().splitlines()
    assert channel.policy(403,None)=='proxy' and channel.policy(403,'AccessDenied')=='review'
    assert channel.policy(502,None)=='temporary'
    cols=gate.spec(br.SOURCE)
    t=np.r_[np.linspace(0,3.44,1968,endpoint=False),np.linspace(3.44,5.,689)]
    assert np.all(np.diff(t)>0)
    assert (br.SOURCE/'E3_KEYS_3126.txt').read_text().splitlines()==channel.batch_keys()+channel.extension(channel.PREFIX+'01_f/',2048,3072)
    with tempfile.TemporaryDirectory(dir='/tmp',prefix='bridge1472-e3-') as tmp:
        tmp=Path(tmp)
        # Keep the entire fixture off the working disk.
        parent=tmp/'01_f'
        parent.mkdir()
        job=parent/'native'
        job.mkdir()
        old=br.HERE
        br.HERE=tmp
        try:
            shutil.copyfile(br.SOURCE/'observations.csv',job/'observations.csv')
            raw=job/'accepted.raw'
            raw.symlink_to(tmp/'accepted.raw')
            raw.touch()
            link=Local(prod.binding('f','OFFLINE_FIXTURE'),tmp)
            step=np.empty(len(t)-1,dtype=[('t','<f8'),('dt','<f8'),('order','u1')])
            step['t'],step['dt'],step['order']=t[1:],np.diff(t),1
            br.save_new(job/'accepted_order.bin',step.tobytes())
            box=br.Outbox(job/'archive',link.binding,32*br.MiB)
            cap=br.Capture1472(job,raw,box)
            first=make(t[:1])
            op=header(dict(list(cols.items())[1:]),1).replace(b'Transient Analysis',b'Operating Point')+first[0,1:].tobytes()
            br.save_new(job/'READY_OP.raw',op)
            import runpy
            cwd=Path.cwd()
            try:
                os.chdir(job)
                runpy.run_path(str(br.SOURCE/'op_check.py'),run_name='__main__')
            finally:
                os.chdir(cwd)
            assert 'let op_verified = 1' in (job/'approved.cmd').read_text()
            h=header(cols,len(t))
            expected=hashlib.sha256(h)
            with raw.open('wb',buffering=0) as f:
                f.write(header(cols,0)[:-5])
                assert cap.poll() is None and cap.initial is None
                f.write(header(cols,0)[-5:])
                for i in range(0,len(t),br.ROWS):
                    payload=make(t[i:i+br.ROWS]).tobytes()
                    expected.update(payload)
                    f.write(payload)
                    cap.poll()
                f.seek(0)
                f.write(h)
            assert cap.done>=br.ROWS and cap.poll(True)=='COMPLETE'
            assert [r['rows'] for r in box.records]==[656,656,656,656,33]
            assert box.used()>0
            box.send(link)
            assert box.seal()
            br.save_new(cap.path/'CLOSED.json',dict(rows=len(t),synthetic=True))
            result=score.score(cap,link,'f',job/'scores')
            rec=br.read(cap.path/'REBUILT.json')
            assert rec['reconstructed_raw_sha256']==expected.hexdigest() and link.gets==10
            assert len(result['channels'])==250 and len(result['supply'])==18
            assert result['counts']['sigma.f.full.hold']==1
            assert result['counts']['theta.f.read']==1
            assert result['directions']['f']['read'][1]==t[1968]
            assert result['directions']['f']['exclusive']['seconds']>.12
            assert result['directions']['f']['peak_comparison'] and result['directions']['r']['quiet_comparison']
            assert all(abs(r['current']['net']-1.25e-7)<1e-18 for r in result['supply'].values())
            assert result['directions']['f']['sigma_screen']['both_durations_pass']
            assert result['directions']['f']['post_q_peak']>.1
            index=prod.publish(job,link,include_runtime=False)
            members=br.read(parent/'META_VERIFIED.json')['members']
            assert 'accepted.raw' not in members and 'accepted_order.bin' in members and index['verified']
            first=br.read(cap.path/'FIRST.json')
            assert len(first['gates'])==222 and first['A']['count']==268 and first['V']['count']==1203
            return dict(passed=True,scope='OFFLINE_FIXTURE_ONLY',native=0,COS=0,gates=222,keys=2102,extended=3126,
                        columns=len(cols),rows=len(t),chunks=[656,656,656,656,33],local_gets=link.gets,
                        expected_sha256=expected.hexdigest(),reconstructed_sha256=rec['reconstructed_raw_sha256'],
                        metadata_replayed=True,raw_byte_equal=True,read_on_block_boundary=True,domains=18,Id=250)
        finally:
            br.HERE=old
if __name__=='__main__':
    print(json.dumps(run(),sort_keys=True))
