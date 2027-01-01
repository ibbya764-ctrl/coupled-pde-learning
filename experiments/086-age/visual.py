from report import *
import matplotlib.pyplot as plt
z=read('packed');a=z[z['world']=='long'];b=read('damping')
fig,axes=plt.subplots(1,2,figsize=(10,4.5),layout='constrained')
ax=axes[0]
for col,c,n in [('original','#784ca1','Growing'),('bytes','#057c79','Packed, same forecasts')]:
 v=a[col].reshape(24,-1)/1024
 x=np.arange(1,97)
 ax.fill_between(x,*np.percentile(v,[10,90],axis=0),color=c,alpha=.10)
 ax.plot(x,v.mean(0),color=c,label=n,lw=2.5)
ax.axhline(24,ls='--',color='#525962',label='Original six slots')
ax.axhline(3.01,ls=':',color='#b85b32',label='8-bit six slots')
ax.set(xlabel='Episode',ylabel='Stored array payload (KiB)',ylim=(0,49))
ax.set_title('Storage across 12 environments',loc='left')
ax.legend(frameon=False,fontsize=8)
ax=axes[1]
for i,(m,c,n) in enumerate([('fixed','#784ca1','Fixed persistence'),('learn','#057c79','Learned persistence')]):
 v=[b['error'][(b['episode']>=6)&(b['mode']==m)&(b['memory']==1)&(b['rho']==r)].mean()*100 for r in [1,.93,.8]]
 bars=ax.bar(np.arange(3)+(i-.5)*.35,v,.34,color=c,label=n)
 ax.bar_label(bars,fmt='%.1f',fontsize=9,padding=3)
ax.set_xticks(range(3),['1.00','0.93','0.80']);ax.set(xlabel='True velocity retention per step',ylabel='Mean relative error (%)',ylim=(0,390))
ax.set_title('Forecast error after 12 steps',loc='left');ax.legend(frameon=False,fontsize=9,loc='upper left')
for ax in axes:ax.spines[['top','right']].set_visible(False)
fig.supxlabel('24 runs per experiment. Shading shows the 10th to 90th percentiles. Both forecasts use growing memory.',fontsize=10)
fig.savefig('memory_results.png',dpi=165)
fig.savefig('small.png',dpi=75)
