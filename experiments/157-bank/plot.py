import matplotlib.pyplot as plt, pandas as pd
d=pd.read_csv('results.csv')
fig,axes=plt.subplots(1,3,figsize=(10,3.8),sharey=True)
for ax,h,title in zip(axes,[1,2,3],['First exposure to B','Return to A','Return to B']):
    for name,label,color in [('single','One protected trace','#c45327'),('expand','Expandable memory','#067775')]:
        s=d[(d.block==h)&(d.method==name)].groupby('i').error.mean()*100
        ax.plot(s.index+1,s,color=color,label=label,lw=2.4)
    ax.set_title(title,fontsize=12,weight='bold');ax.grid(axis='y',alpha=.2)
    ax.set_xlim(1,80);ax.set_xticks([1,20,40,60,80]);ax.set_ylim(0,205)
    ax.spines[['right','top']].set_visible(False)
axes[0].set_ylabel('Relative forecast error (%)')
axes[1].set_xlabel('Episode after the change')
fig.legend(*axes[0].get_legend_handles_labels(),loc='upper center',ncol=2,frameon=False)
fig.tight_layout(rect=[0,0,1,.88]);fig.savefig('switches.png',dpi=160);fig.savefig('test.png',dpi=75)
