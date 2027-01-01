import matplotlib.pyplot as plt, numpy as np,csv
d=list(csv.DictReader(open('memory.csv')))
fig,axes=plt.subplots(1,2,figsize=(9,4.35),sharey=True)
keys=['none','self','subset6','quant4','quant8','exact']
for ax,key,title in zip(axes,['error','count'],['Wave error (%)','Replay updates per site']):
    for j,k in enumerate(keys):
        val=np.mean([float(r[key]) for r in d if r['method']==k])*(100 if key=='error' else 1)
        ax.barh(j,val,color='#08786a' if k=='quant8' else '#a9c0cf',height=.57)
        ax.text(val+.35,j,f'{val:.2f}',va='center')
    ax.set_xlim(0,23 if key=='error' else 29)
    ax.set_yticks(range(len(keys)),['No replay','Self-generated','6 of 24 frames','4-bit values','8-bit values','Full precision'])
    ax.set_title(title,fontsize=12,weight='bold')
    ax.spines[['top','left','right']].set_visible(False)
    ax.tick_params(axis='y',length=0)
axes[0].invert_yaxis()
fig.suptitle('Which memories are worth keeping for replay?',weight='bold',fontsize=14)
fig.tight_layout();fig.savefig('memory_test.png',dpi=165);fig.savefig('small.png',dpi=80)
