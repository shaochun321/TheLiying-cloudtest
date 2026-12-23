from fetch_common import *
import csv
def probe(folder,case):
 p=D/folder/'native'
 root=p/'archive'
 hdr=read(root/'FORMAT.json')
 r= [json.loads(x) for x in (root/'COS.jsonl').read_text().splitlines()]
 bs=[json.loads(x) for x in (root/'BLOCKS.jsonl').read_text().splitlines()]
 vc.CANDIDATE=r[0]['key'].rsplit('/',1)[0]+'/'
 ts=np.r_[0.,np.fromfile(p/'accepted_order.bin',dtype='d,d,u1')['f0']]
 assert len(ts)==read(p/'COMPLETED.json')['points'] and np.all(np.diff(ts)>0)
 events=read(p/'WINDOWS.json')['events']
 late='f' if case=='xy' else 'r'
 indices={}
 for k,t0 in [('pre',3.14),('dual',3.16),('release_before',3.258),('release_after',3.260),('q',events['q_'+late+'_full'][0]['start'][1]),('p',events['p_'+late+'_full'][0]['start'][1]),('after',3.28),('tail',3.749)]:
  i=int(ts.searchsorted(t0))
  indices.setdefault(i//1536,[]).append((k,i))
 sources=(p/(case+'.pwl.inc')).read_text().split('PWL(')[1:]
 pwl=[np.fromstring(x.split(')')[0].replace('\n+',' '),sep=' ').reshape(-1,2).T for x in sources]
 assert len(pwl)==6
 def pull(idx):
  rec=r[idx];b=bs[idx];url,_=vc.VerifiedCOS.validate_link(o,rec['key'],'GET')
  for _ in range(4):
   try:
    status,data=vc.send('GET',url,None,20)
    if status==200:break
   except OSError:pass
   time.sleep(2)
  else:raise RuntimeError(idx)
  assert digest(data)==rec['sha256']
  body=cos.unpack(data,b);start=b['columns'][0][0]
  a=np.array([decode_col(body[off-start:off-start+n],b['rows']) for off,n in b['columns']])
  assert digest(a.T.tobytes())==b['raw_payload_sha256']
  for k,i in indices[idx]:
   d=dict(zip(hdr['names'],a[:,i-b['first_row']]))
   def v(x):return d['v('+x+')']
   t=d['time'];assert abs(t-ts[i])<1e-12
   mech=[np.interp(t,*s) for s in pwl]
   yield [case,k,i,t,np.mean(mech[:3])-np.mean(mech[3:]),*[v(n+'_hist')-v(n+'_zero') for n in measure.P],*[v(n+'_aqb') for n in measure.P],v('plus_full')-v('div_full'),v('q_'+late+'_full'),v('p_'+late+'_full'),rec['key'],b['raw_payload_sha256']]
 with cf.ThreadPoolExecutor(3) as pool:
  for rows in pool.map(lambda i:list(pull(i)),indices):
   for row in rows:writer.writerow(row);print(*row[:10])
o=vc.read_objects(Path(sys.argv[1]))
with Path(__file__).with_name('history.csv').open('w') as f:
 writer=csv.writer(f);writer.writerow('case event row time_s pwl_RminusL_m_s2 front_R_V front_L_V aqb_R_V aqb_L_V plus_div_V late_q_V late_p_V key raw_sha256'.split())
 for folder,case in [('01_xy','xy'),('02_minus_xy_R1','minus_xy')]:probe(folder,case)
