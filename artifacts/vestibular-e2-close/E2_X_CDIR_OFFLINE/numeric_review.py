"""Read-only step evidence. Does not infer rejected owners outside trace coverage."""
from pathlib import Path
import numpy as np
import csv,collections,hashlib,json
def audit(p,points,endpoint,historical=False):
    def records(fn):
        with (p/fn).open() as f:return list(csv.DictReader(f,delimiter=chr(9)))
    files=['accepted_order.bin','attempts.tsv','truncations.tsv']
    hashes={}
    missing=historical and (p/files[0]).is_symlink() and not (p/files[0]).is_file()
    for f in files:
        if missing and f==files[0]:continue
        with (p/f).open('rb') as file:hashes[f]=hashlib.file_digest(file,'sha256').hexdigest()
    if not missing:
        a=np.fromfile(p/files[0],dtype=[('t','<f8'),('h','<f8'),('k','u1')])
        if len(a)+1!=points or len(a)*17!=(p/files[0]).stat().st_size:raise ValueError('incomplete order binding')
        if not (np.all(np.isfinite(a['t'])) and np.all(np.diff(a['t'])>0) and a['t'][0]>0 and abs(a['t'][-1]-endpoint)<1e-10):raise ValueError('time')
        if not (np.all(np.isfinite(a['h'])) and np.all(a['h']>0) and np.isin(a['k'],[1,2]).all()):raise ValueError('step/order')
    t=records(files[1]);tr=records(files[2]);before=[z for z in t if float(z['time_s'])<=.0601]
    ids=[u['id'] for u in before if u['decision']=='lte_reject']
    owners=collections.defaultdict(list)
    for u in tr:
        if u['pass']=='1':owners[u['id']].append(u['instance'])
    freq=collections.Counter(owners[u][0] for u in ids if len(owners[u])==1)
    w=[]
    if not missing:
        for lo,hi in [(0,.02),(.02,.06),(.06,.2),(.2,2.4)]:
            b=a[(a['t']>lo)&(a['t']<=hi+1e-12)]
            w.append(dict(lo=lo,hi=hi,n=len(b),gear1=int((b['k']==1).sum()),gear2=int((b['k']==2).sum()),
                sub_us=int((b['h']<1e-6).sum()),min_s=float(b['h'].min()),median_s=float(np.median(b['h']))))
    return dict(order_status='UNMEASURED_local_link_missing' if missing else 'CHECKED_count_time_order',expected_points=points,hashes=hashes,windows=w,trace_last=max(float(u['time_s']) for u in t),
        init_attempts=len(before),init_lte_rejections=len(ids),unique_first_pass_count=sum(freq.values()),
        top5=freq.most_common(5),other_or_missing=len(ids)-sum(freq.values()),later_rejection_attribution='UNMEASURED')
if __name__=='__main__':
    out={}
    for name in ['VESTIBULAR_D_X/01_Rp','VESTIBULAR_D_X/02_Rm','VESTIBULAR_D_X/03_S','VESTIBULAR_D_X_THETA/01_f','VESTIBULAR_D_X_THETA/02_r','VESTIBULAR_D_X_THETA/03_S','D3_X_THETA_A200_R2/01_f','D3_X_THETA_A200_R2/02_r']:
        p=Path('/workspace/output')/name/'native'
        a=json.loads((p/'ARCHIVED.json').read_text())
        result=out[name]=audit(p,a.get('rows',a.get('complete_records')),2.4,historical=True)
        print(name,result['trace_last'],result['init_lte_rejections'],result['unique_first_pass_count'],result['top5'][:1])
    print('No E2 data. Historical telemetry only.')
    Path('NUMERIC_REFERENCE.json').write_text(json.dumps(out,indent=2)+chr(10))
