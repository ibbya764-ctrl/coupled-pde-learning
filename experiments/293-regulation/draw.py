from summarize import *
import matplotlib.pyplot as plt
a=list(csv.DictReader(open('trajectory.csv')))
assert len(a)==3072
fig,axes=plt.subplots(1,2,figsize=(9.6,4.5),sharey=True)
fig.subplots_adjust(left=.085,right=.97,top=.73,bottom=.245,wspace=.12)
fig.text(.04,.91,'How long does the returning wave stay accurate?',weight='bold',size=16)
fig.text(.04,.811,'Mean error at each return across 12 twisted fields. Lower is better.',size=11)
for d,ax in enumerate(axes):
    for m,label,col in [('designed','Previous link correction','#ad5928'),('both','Local feedback with stabilisation','#006d72')]:
        v=np.array([float(x['error']) for x in a if x['method']==m and int(x['disturbed'])==d]).reshape(12,64)
        print(d,m,'mean',v.mean(),'first 8',v[:,:8].mean())
        if m=='designed':ref=v
        else:
            delta=(ref-v).mean(1)
            print('paired advantage',delta.mean(),np.percentile(delta[np.random.default_rng(293).integers(12,size=(5000,12))].mean(1),[2.5,97.5]),sum(delta>0))
        ax.plot(range(1,65),v.mean(0),color=col,lw=2,label=label)
    ax.set_title(['Ordinary gains','Gains perturbed by up to 10%'][d],size=11,weight='bold',loc='left')
    ax.set(xlabel='Circuit',xticks=[1,8,16,32,48,64],xlim=(1,64),ylim=(0,105))
    ax.grid(axis='y',alpha=.22);ax.spines[['top','right']].set_visible(False)
axes[0].set_ylabel('Relative error (%)')
fig.legend(*axes[0].get_legend_handles_labels(),loc='lower center',ncol=2,frameon=False)
fig.savefig('local_echoes.png',dpi=180)
fig.savefig('preview.png',dpi=80)
