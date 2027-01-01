import numpy as np,matplotlib.pyplot as plt
fig,axs=plt.subplots(3,4,figsize=(9,7.6),layout='constrained')
for i,(key,label) in enumerate([('familiar','Familiar speed'),('changed','50% faster'),('fine','Finer waves')]):
 d=np.load('show_'+key+'.npz');e=d['pred']-d['true']
 print(key,d['choice'],np.linalg.norm(e)/np.linalg.norm(d['true']))
 for j,v in enumerate([d['start'],d['pred'],d['true'],e]):
    a=axs[i,j];a.imshow(v,cmap='RdBu_r',vmin=-2.5,vmax=2.5,interpolation='nearest')
    a.set_xticks([]);a.set_yticks([])
    if not j:a.set_ylabel(label,fontsize=11)
    if not i:a.set_title(['Last observation','Forecast','Actual wave','Signed error'][j],fontsize=12)
    for s in a.spines.values():s.set_visible(False)
fig.suptitle('Twelve steps ahead on unfamiliar wave patterns',fontsize=16,weight='bold')
fig.supxlabel('First example from run 1 • independent sensor noise • same colour scale throughout',fontsize=10)
fig.savefig('wave_forecasts.png',dpi=170)
fig.savefig('small.png',dpi=75)
