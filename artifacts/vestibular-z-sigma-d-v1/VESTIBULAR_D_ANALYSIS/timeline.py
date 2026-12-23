import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties
from pathlib import Path
import json
p=Path(__file__).resolve().parent
m=json.loads((p/'mirror.json').read_text())
c=json.loads((p/'TplusZ_corrected.json').read_text())
font=lambda size,b=False:FontProperties(fname='/usr/share/fonts/opentype/noto/NotoSansCJK-'+('Bold' if b else 'Regular')+'.ttc',size=size)
ink='#142f43';gray='#496277';r='#007e80';f='#ba5018'
fig,axs=plt.subplots(3,1,figsize=(12,9.3))
fig.subplots_adjust(left=.15,right=.94,top=.86,bottom=.105,hspace=.64)
fig.text(.035,.95,'石耳 Σ  |  首峰方向随左右站互换，后续输出受保持时序影响',fontproperties=font(19,True),color=ink)
fig.text(.035,.912,'实条表示有效保持，竖线表示 q 上升，圆点表示 p 上升。青色对应左站与 r 向，橙色对应右站与 f 向。',fontproperties=font(11),color=gray)
for i,(w,title) in enumerate(zip([*m.values(),c],['xy    左站先进入，r 先发放','minus_xy-R1    右站先进入，f 先发放','TplusZ    双站同步进入，两方向均静默'])):
 ax=axs[i];lo,hi=(3,3.75) if i<2 else (0,2.4)
 ax.set(xlim=(lo,hi),ylim=(-.6,5.6))
 ax.set_yticks([5,4,3,2,1,0],['左站保持','右站保持','r 事件','f 事件','r 保持','f 保持'],fontproperties=font(10))
 ax.spines[:].set_visible(False);ax.tick_params(length=0,colors=gray,pad=6)
 ax.set_title(title,loc='left',fontproperties=font(12,True),color=ink,pad=10)
 ax.set_xticks(([3,3.075,3.15,3.26,3.4,3.54,3.625,3.75] if i<2 else [0,.2,.409,.8,1.139,1.4,1.8,2.1,2.4]))
 ax.grid(axis='x',color='#d4dfe3',linewidth=.5,zorder=-1)
 if i<2:
  ax.axvspan(3,3.13,color='#e2f3fa');ax.axvspan(3.15,3.54,color='#f1f1ed')
 else:ax.axvspan(.40888471,1.13866,color='#ebf1fa')
 for y in range(6):ax.axhline(y,color='#dce5e9',lw=.7)
 for t,dr,color in [(0,'r',r),(1,'f',f)]:
  for k,y in [('xy_x'+('minus' if not t else 'plus')+'_aqb',5-t),('xs_full.reverse_full_sgw12'+dr+'_op_aqb',1-t)]:
   for e in w['events'][k]:
    if e['effective']:ax.plot([e['start'][1],e['end'][1] if e['end'] else hi],[y,y],lw=7,solid_capstyle='butt',color=color)
  for name in ['q','p']:
   x=[e['start'][1] for e in w['events'][name+'_'+dr+'_full'] if e['effective']]
   ax.scatter(x,[3-t]*len(x),s=80 if name=='q' else 30,marker='|' if name=='q' else 'o',color=color,zorder=5)
 ax.text(1.033,-.11,'s',transform=ax.transAxes,color=gray)
fig.text(.035,.028,'上两图浅蓝为首峰评分窗，灰色为机械差近零段。下图浅蓝为有效共注入窗。各图横轴独立，实条到右边界表示截止时仍有效。',fontproperties=font(10),color=gray)
fig.savefig(p/'timeline.png',dpi=165)
import numpy as np
import csv
rows=list(csv.DictReader((p/'crossing_samples.csv').open()))
fig,axs=plt.subplots(2,2,figsize=(11,6.5),sharex=True,sharey='row',gridspec_kw={'height_ratios':[1,2]})
fig.subplots_adjust(left=.09,right=.97,top=.79,bottom=.17,hspace=.07,wspace=.12)
fig.text(.05,.925,'首个 q 先翻转，约 2 µs 后膜电位与参考电位才相交',fontproperties=font(18,True),color=ink)
fig.text(.05,.86,'下图两条线均减去 q 越半轨后首个采样点的 h，保留两节点实际电压差。',fontproperties=font(11),color=gray)
for i,(case,title) in enumerate([('xy','xy  ·  r 向'),('minus_xy','minus_xy-R1  ·  f 向')]):
 a=np.array([[float(row[k]) for k in ['time_s','q_V','vm_V','h_V']] for row in rows if row['case']==case and row['n']=='1'])
 t,q,vm,h=a.T;j=np.flatnonzero(q>=1.5)[0];t=(t-t[j])*1e6
 k=np.flatnonzero((vm>=h)&(t>0))[0]
 top,bot=axs[:,i];top.plot(t,q,color=ink);top.set_title(title,fontproperties=font(11,True),color=ink)
 bot.plot(t,(vm-h[j])*1e3,color=r,lw=2,label='vm');bot.plot(t,(h-h[j])*1e3,color=f,lw=2,label='h')
 for ax in (top,bot):
  ax.set_xlim(-3,5);ax.axvline(0,color=gray,ls='--',lw=1);ax.axvspan(t[k-1],t[k],color='#d3e2ec');ax.spines[:].set_visible(False);ax.grid(axis='y',color='#d8e2e9');ax.tick_params(length=0,colors=gray)
 bot.set_xlabel('µs',color=ink);bot.legend(frameon=False);top.set_ylim(-.2,3.25)
axs[0,0].set_ylabel('q  (V)');axs[1,0].set_ylabel('mV')
fig.text(.05,.045,'虚线为 q 越半轨后的首点，蓝带为 vm−h 由负转正的原生夹区。显示使用相对时间，评分使用原生时刻。',fontproperties=font(10),color=gray)
fig.savefig(p/'threshold.png',dpi=165)
