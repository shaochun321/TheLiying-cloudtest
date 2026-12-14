"""Offline self tests. Never call ngspice."""
import tempfile
from tools.joint_io import *
from tools.joint_archive import mock_header,mock_chunk
from reconstruction.joint_preflight import OUT,D,validate_columns
from reconstruction.joint_readout import channel,loads,history,charge,difference,export,contrasts
import numpy as np

def run():
    names=json.loads((OUT/'COLUMNS.json').read_text())
    spec=json.loads((OUT/'CURRENTS.json').read_text())
    v={k:np.zeros(5) for k in names}
    v['time']=np.arange(5.)
    for name,obj in spec.items():
        d,_,s,_=obj['terminals_DGSB']
        v[name][:]=1e-9
        if s!='0': v['v('+s+')'][:]=0
        v['v('+d+')'][:]=[-1,-1,1,1,1]
        assert np.allclose(channel(v,name,obj),[-1e-9]*2+[1e-9]*3,atol=1e-20)
    for side in 'lr':
        v[f'v({side}_fork_x_gyro_rail)'][:]=3
        v[f'v({side}_fork_x_gyro_aqb)'][2:]=3
        assert history(v,side)[0]['qualification']=='UNMEASURED'
        assert (loads(v,side)['I']==0).all()
        assert charge(v,side,'both',0,4)['total_C']==0
    assert (difference({tag:(v['time'],v['time']) for _,tag in QUEUE})[1]==0).all()
    with tempfile.TemporaryDirectory() as tmp:
        dest=Path(tmp)/"scores"
        export(v,dest,spec,{"sample":(0,4)})
        assert contrasts({tag:dest for _,tag in QUEUE},"r",{"sample":(0,4)},Path(tmp)/"D.npz")=={"sample":0}
        raw=Path(tmp)/'synthetic.raw'
        raw.write_bytes(mock_header(1024)+mock_chunk(0,1024))
        test=compress_complete(raw,raw.with_suffix('.zst'))
        h=mock_header(1).split(b'Variables:\n')[0]+b'Variables:\n'
        def header(cols):
            raw.write_bytes(h+''.join(f"{i} {n} {'current' if n.startswith('i(') else 'voltage'}\n" for i,n in enumerate(cols)).encode()+b'Binary:\n')
        header(names)
        assert len(validate_columns(raw))==806
        from reconstruction.joint_preflight import archive_closed
        from tools.joint_io import retrieve
        job=Path(tmp)/'run-300'
        job.mkdir()
        a=np.zeros((1024,806),dtype='<f8')
        a[:,0]=np.linspace(0,2.4,len(a))
        payload=raw.read_bytes().replace(b'No. Points:            1',b'No. Points:         1024')+a.tobytes()
        (job/'accepted.raw').write_bytes(payload)
        archive_closed(job)
        retrieve(job/'archive',job/'retrieved.raw')
        assert (job/'retrieved.raw').read_bytes()==payload
        header(names[:-1]+['i(@wrong[id])'])
        try:validate_columns(raw)
        except (ValueError,RuntimeError,AssertionError):pass
        else:raise AssertionError('bad column accepted')
    codec.save(OUT/'SELFTEST.json',dict(synthetic=True,pack_retrieval_1024=True,full_raw_zstd=test,channel_signs=32,wrong_name_rejected=True))
    data=measure(OUT)
    data['historical_sample']=sample(D/'run-297/accepted.raw.zst')
    codec.save(OUT/'STORAGE.json',data)
    print(data)

if __name__=='__main__':run()
