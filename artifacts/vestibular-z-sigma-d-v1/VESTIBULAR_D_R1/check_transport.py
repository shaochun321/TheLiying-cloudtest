"""Use a disposable process and scripted HTTP outcomes. Zero solver starts."""
from recovery import *
import subprocess,tempfile
def state(proc):
    return Path('/proc',str(proc.pid),'stat').read_text().split()[2]
def check():
    with tempfile.TemporaryDirectory() as tmp:
        p=Path(tmp)
        (p/'solver.log').touch()
        w=Watch(p)
        proc=w.proc=subprocess.Popen(['sleep','300'])
        try:
            link=Link(p,p/'unused',w)
            link.link=lambda *args:('https://invalid.invalid/',time.time()+5000)
            absent=(404,b'<Code>NoSuchKey</Code>')
            ok=(200,b'sample')
            def run(plan,data=b'sample'):
                calls=[]
                delays=[]
                def mock(method,key,n,end,payload=None):
                    calls.append(method)
                    return plan.pop(0)
                def wait(k,n,why,write):
                    w.hold()
                    time.sleep(.03)
                    w(p)
                    assert state(proc)=='T' and w.paused
                    delays.append(WAIT[min(n-1,len(WAIT)-1)])
                link.attempt=mock
                link.wait=wait
                link.transfer(dict(key='test',bytes=6,sha256=digest(b'sample')),data)
                time.sleep(.03)
                assert not plan and state(proc) in ['S','R'] and not w.paused
                print(calls,delays,'same live PID',proc.pid)
                return calls,delays
            assert run([(401,b''),absent,absent,(503,b''),absent,(None,b''),absent,(200,b''),ok])==(['PUT','GET','GET','PUT','GET','GET','GET','PUT','GET'],[300,600,900])
            assert run([(None,b''),ok])[0]==['PUT','GET']
            assert run([(200,b''),(401,b''),ok])[0]==['PUT','GET','GET']
            assert run([(503,b''),ok],None)[0]==['GET','GET']
            try:run([(409,b''),(200,b'different')])
            except vc.TransportStop as exc:assert 'mismatch' in str(exc)
            else:raise AssertionError
            print('conflict stopped; zero ngspice starts')
        finally:
            proc.kill()
            proc.wait()
if __name__=='__main__':check()
