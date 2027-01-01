import pandas as pd,numpy as np,matplotlib.pyplot as plt
d=pd.read_csv('stream.csv')
fig,axes=plt.subplots(1,3,figsize=(11,4.5),sharey=True,layout='constrained')
for i,ax in enumerate(axes,1):
    for m,name,c in [('forget','No recall','#697c90'),('leaky','Unprotected memory','#b75d33'),('full','Protected memory','#00796c')]:
        q=d[(d.method==m)&(d.block==i)].groupby('i').error.mean()*100
        ax.plot(q.index+1,q,color=c,lw=2,label=name)
    ax.set_xlabel('Episode after switch');ax.set_title(['First B','Return to A','Return to B'][i-1],weight='bold')
    ax.spines[['right','top']].set_visible(False);ax.set_xlim(1,80);ax.set_xticks([1,20,40,60,80])
axes[0].set_ylabel('Relative forecast error (%)')
axes[1].legend(frameon=False,fontsize=9)
fig.suptitle('How quickly did the wave model adapt?',weight='bold',fontsize=15)
fig.supxlabel('Mean over 32 runs. Each episode begins with fresh waves. The speed profile changes without warning.',fontsize=10)
fig.savefig('recall_curve.png',dpi=160);fig.savefig('small.png',dpi=75)
