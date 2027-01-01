import numpy as np, matplotlib.pyplot as plt
def profile(seed):
 d=np.load(f'profile{seed}.npz')
 return [d['gain'][d['test']&(d['region']==i)].mean() for i in range(16)]
y=np.array([profile(i) for i in range(1,17)])
print(np.nanmean(y,0))
fig,ax=plt.subplots(figsize=(8,3.9))
fig.subplots_adjust(left=.12,bottom=.19,top=.78,right=.96)
fig.text(.06,.9,'Where did the field trust neighbouring loops?',fontsize=16,weight='bold')
fig.text(.06,.82,'Each thin line is one run. The dark line averages 16 runs on hidden loops.',fontsize=10)
ax.axvspan(-.5,7.5,color='#dbf5ed');ax.axvspan(7.5,15.5,color='#fff0dc')
ax.axhline(0,color='#889295',lw=1)
ax.plot(y.T,color='#496875',alpha=.22,lw=1)
ax.plot(np.nanmean(y,0),marker='o',ms=4,color='#153858',lw=2.5)
ax.set(ylim=(-1,1.31),xlim=(-.5,15.5),xticks=range(16),yticks=[-1,-.5,0,.5,1],ylabel='Learned multiplier',xlabel='Row after aligning the regions for display')
for x,name in [(3.5,'Smooth'),(11.5,'Irregular')]:ax.text(x,1.08,name,ha='center',weight='bold')
ax.spines[:].set_visible(False)
ax.tick_params(length=0,pad=5)
fig.savefig('loop_trust.png',dpi=170)
