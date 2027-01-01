import numpy as np,matplotlib.pyplot as plt,csv
s=list(csv.DictReader(open('pathways.csv')))
fig,axs=plt.subplots(1,2,figsize=(9,4.2))
for ax,metric,title in zip(axs,['double','error'],['Both sources identified (%)','Wave forecast error (%)']):
    for i,(k,l,c) in enumerate([('independent','independent2','#bd5528'),('feedback','replay','#02766c')]):
        a=np.array([[float(z[metric])*100 for z in s if z['method']==m] for m in [k,l]])
        for v in a.T:ax.plot([0,1],v,color=c,lw=.8,alpha=.16)
        m=a.mean(1)
        ax.plot([0,1],m,color=c,lw=2.8,marker='o',label=['Independent','With feedback'][i])
        for x,y in enumerate(m):ax.text(x+(.045 if x else -.045),y,f'{y:.1f}',ha='left' if x else 'right',va='center',weight='bold',color=c)
    ax.set_xticks([0,1],['One pass','After replay']);ax.set_xlim(-.32,1.32)
    ax.set_ylim(0,105 if metric=='double' else 55);ax.grid(axis='y',alpha=.22)
    ax.set_title(title,weight='bold',fontsize=12)
    ax.spines[['right','top']].set_visible(False)
fig.legend(*axs[0].get_legend_handles_labels(),loc='lower center',frameon=False,ncol=2)
fig.tight_layout(rect=(0,.09,1,1));fig.savefig('replay.png',dpi=160);fig.savefig('preview.png',dpi=80)
