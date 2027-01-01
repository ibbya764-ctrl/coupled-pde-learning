import numpy as np,matplotlib.pyplot as plt
fig,ax=plt.subplots(figsize=(8,4.3))
fig.subplots_adjust(left=.1,right=.96,top=.75,bottom=.16)
fig.text(.07,.9,'Can the field fill in missing links?',fontsize=18,weight='bold',color='#152943')
fig.text(.07,.815,'Mean strength of initially hidden links in one smooth geometry, with no new observations',fontsize=10)
for lab,col,name in [('scatter','#047a75','Scattered gaps'),('block','#bd5520','6 × 6 gap')]:
 d=np.load('progress_'+lab+'.npz')
 y=d['log'][:,d['hidden']]
 y=np.vstack([np.zeros(y.shape[1]),y])
 ax.plot(y,color=col,lw=.7,alpha=.07)
 ax.plot(y.mean(1),color=col,lw=3)
 ax.text(46,y[-1].mean()+(.059 if lab=='block' else -.13),name+'   %.1f%%'%(100*y[-1].mean()),color=col,ha='right',weight='bold')
ax.set(ylim=(-.025,1.035),xlim=(0,48),xticks=range(0,49,8),yticks=[0,.25,.5,.75,1],yticklabels=['0','25%','50%','75%','100%'],xlabel='Field update')
ax.grid(axis='y',alpha=.22)
ax.spines[:].set_visible(False)
ax.tick_params(length=0,pad=7)
fig.savefig('field_growth.png',dpi=180)
fig.savefig('small.png',dpi=80)
