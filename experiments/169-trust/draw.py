import numpy as np,matplotlib.pyplot as plt
fig,axs=plt.subplots(2,1,figsize=(8,5.4),height_ratios=[1.2,1])
for k,label,color in [('loop','Repeated circuits','#10776d'),('reflect','Turning back','#c55b27'),('reversing_loop','Reversing after one circuit','#58549e')]:
    p=np.load(k+'.npy')
    x,y=(p-(p.max(0)+p.min(0))/2).T
    a=np.unwrap(np.arctan2(y,x))
    turns=(a-a[0])/(2*np.pi)
    turns*=np.sign(turns[30])
    for i,ax in enumerate(axs):
        if i==0 or k!='loop':ax.plot(turns,color=color,lw=1.7,label=label)
for ax in axs:
    ax.spines[['top','right']].set_visible(False);ax.grid(axis='y',alpha=.25);ax.set_xlim(0,511)
    ax.set_ylabel('Net turns')
axs[0].set_title('How far did the inferred wave conditions travel around the centre?',loc='left',weight='bold')
axs[0].legend(frameon=False,loc='upper left')
axs[1].set_title('A closer look at two paths that reverse',loc='left',fontsize=11)
axs[1].set_xlabel('Observation number')
fig.tight_layout();fig.savefig('turns.png',dpi=160);fig.savefig('small.png',dpi=80)
