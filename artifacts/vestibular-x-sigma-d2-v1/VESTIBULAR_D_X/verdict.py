"""D2: qualify event chains on native brackets. No inferred mechanical direction."""
import numpy as np
Y,N,U='OBSERVED','NOT OBSERVED','UNMEASURED'
def judge(data,o,wins,P,arms):
 t=data['time'];a=o['arms'];ev=o['events']
 def v(k):return data['v('+k+')']
 def status(b):return Y if b else N
 def peak(b):return max(map(abs,b))
 def hits(key,s,carry=False):
  return [e for e in ev[key] if e['effective'] and e['start'][1]<=t[s.stop-1] and
   (e['start'][1]>=t[s.start] or carry and (not e['end'] or e['end'][1]>t[s.start]))]
 def quiet(arm,d,k,limit):
  s=wins[k]
  return not any(hits(n+'_'+d+'_'+arm,s,True) for n in ('q','p')) and peak(a[arm][d][k]['delta_L'])<limit
 def released(s):
  return all(np.all(v(p+'_aqb')[s]>=.9*v(p+'_rail')[s]) for p in P)
 def heads(b,s):
  return all(np.all(v('xs_'+b+'.reverse_full_sgw12'+d+'_op_aqb')[s]>=.9*v('rail_'+b)[s]) for d in 'fr')
 def parent_quiet(s):
  return released(s) and not any(hits(k,s,True) for p in P for k in [p+'_p','xg_'+p+'.reverse_front_p_col_q',p+'_aqb'])
 def prior(k):
  s=wins[k]
  return parent_quiet(s) and all(heads(b,s) and peak(a[b]['input'][k]['diff_V'])<.001 and all(quiet(b,d,k,1e-4) for d in 'fr') for b in arms)
 ready=prior('pre') and not o['por_abnormal']
 out={'pre_quiet':status(prior('pre')),'por_normal':status(not o['por_abnormal']),'tail':{},'overlap':{},'second':{},'common':{},'rest_ripple':{}}
 for b in arms:
  arm=a[b]
  rp=arm['input']['rest']
  ranges={k:float(np.ptp(rp[k])) for k in ['diff_V','I1','I2']}
  for d in 'fr':ranges[d+'_L']=float(np.ptp(arm[d]['rest']['delta_L']))
  out['rest_ripple'][b]=ranges
  ready &= ranges['diff_V']<=.001 and max(ranges['I1'],ranges['I2'])<=1e-9 and max(ranges['f_L'],ranges['r_L'])<=1e-4
  s=wins['tail']
  out['tail'][b]=status(released(s) and heads(b,s) and all(quiet(b,d,'tail',.001) for d in 'fr') and all(peak(x)<.005 for x in arm['input']['tail']['edge_V'][:2]))
  common={}
  for k,u in arm['input'].items():
   if k.startswith(('stable','entry','exit')):
    lo,hi=u['time'];s=slice(t.searchsorted(lo),t.searchsorted(hi,'right'))
    common[k]=dict(time=u['time'],differential=peak(u['diff_V']),common_V=u['common_V'],events=sum(len(hits(n+'_'+d+'_'+b,s,True)) for d in 'fr' for n in ('q','p')),load=max(peak(arm[d][k]['delta_L']) for d in 'fr'))
  stable=[c for k,c in common.items() if k.startswith('stable')]
  out['common'][b]=dict(windows=common,stable_suppression=status(all(c['differential']<=.005 and not c['events'] and c['load']<.001 for c in stable)) if stable else U)
 out['baseline_valid']=status(ready)
 if o['case']=='S':
  out['quiet_whole']=status(prior('whole') and ready)
  return out
 def prolonged(m):return any(x[2]>=.001 for x in m)
 def ordered(seq):
  if any(not x for x in seq):return N
  if any(y[1]<x[0] for x,y in zip(seq,seq[1:])):return N
  if any(x[1]-x[0]>.0001 for x in seq) or any(x[1]>=y[0] for x,y in zip(seq,seq[1:])):return U
  return Y
 def path(k,b,d):
  s=wins[k];m=a[b][d][k];z=a[b]['input'][k]
  h=[hits(n+'_'+d+'_'+b,s) for n in ('q','p','pb')]
  seq=[r[0]['start'] if r else None for r in h]+[m['drive_on'],m['L_10mV']]
  count=[len(r) for r in h]
  order=ordered(seq)
  return dict(parent=status(prolonged(z['exclusive'])),edge=status(prolonged(z['directed'])),q_p_pb=count,order=order,brackets=seq,
   load=status(m['delta_L'][1]>=.01 and m['cap_C']>=1e-9),reverse_quiet=status(quiet(b,'fr'[d=='f'],k,.001)),Q_R_resolved=bool(m['Q_R']['resolved']))
 d=o['target'];rev='r' if d=='f' else 'f'
 for k,s in wins.items():
  if k.startswith('overlap'):
   x=a['full']['input'][k]
   out['overlap'][k]=dict(time=x['time'],diff_V=x['diff_V'],common_V=x['common_V'],carried_or_new={n:len(hits(n,s,True)) for n in ('q_f_full','q_r_full','p_f_full','p_r_full')},new={n:len(hits(n,s)) for n in ('q_f_full','q_r_full','p_f_full','p_r_full')})
  if k.startswith('second'):
   out['second'][k]=dict(target=rev,with_history=True,full=path(k,'full',rev),restored=path(k,'restored',rev),open_quiet=status(all(quiet('open',l,k,.001) for l in 'fr')))
 out['first_qualification']=U
 if not o['windows_s']['first']:return out
 f,r=[path('first',b,d) for b in ('full','restored')]
 m,n=[a[b][d]['first'] for b in ('full','restored')]
 s=wins['first']
 rail=max(abs(v('rail_open')[s]-v('rail_full')[s]))
 match=(f['q_p_pb'][:2]==r['q_p_pb'][:2] and all(x and y and abs(x[1]-y[1])<=.0005 for x,y in zip(f['brackets'][:2],r['brackets'][:2])) and abs(m['delta_L'][1]-n['delta_L'][1])<=max(.001,.05*m['delta_L'][1]) and abs(m['Q_R']['trapezoid']-n['Q_R']['trapezoid'])<=max(1e-11,.05*m['Q_R']['absolute']))
 op=all(quiet('open',l,'first',.001) for l in 'fr')
 out['first']=dict(full=f,restored=r,restoration=status(match),open_quiet=status(op),open_rail_difference_V=rail)
 if ready and rail<=.001 and o['armed_at'] and o['armed_at'][1]<=t[s.stop-1] and f['parent']==Y and all(z['order']!=U and z['Q_R_resolved'] for z in (f,r)):
  out['first_qualification']=status(match and op and all(all(z[key]==Y for key in ['parent','edge','order','load','reverse_quiet']) for z in (f,r)))
 return out
