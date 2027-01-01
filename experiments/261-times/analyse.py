from show import read
import csv,numpy as np
import matplotlib.pyplot as plt
def summary(name,n):
    a=read(name)
    rows=list(csv.DictReader(open(name+'.csv')))
    assert len(rows)==len(a)*18*n
    for key,x in a.items():
        kind,mode=key
        assert np.isfinite(x).all() and x.shape==(n,9)
        sub=[r for r in rows if (r['kind'],r['mode'])==key and r['phase']=='1']
        assert np.array_equal(np.array([int(r['seed']) for r in sub]).reshape(n,9)[:,0],np.arange(101 if name=='test' else 201,(101 if name=='test' else 201)+n))
        if name=='matched':assert np.array_equal(x[:,0],a[kind,'direct'][:,0])
        print(kind,mode,'start 16 32 80',x.mean(0)[[0,3,5,8]].round(2),'within across',np.array([[float(row[f]) for f in ('same','different')] for row in sub if row['t']=='80']).mean(0).round(4))
    for key,x in a.items():
        t=np.array([0,4,8,16,24,32,48,64,80])
        area=((x[:,1:]+x[:,:-1])*np.diff(t)/160).sum(1)
        print(*key,'time mean',round(area.mean(),3))
    for kind in sorted(set(k for k,m in a)):
        for m,b in [('both','error'),('fast','direct'),('signed','error'),('signed','direct'),('soft','direct')]:
            diff=a[kind,m]-a[kind,b]
            for q in (3,8):
                delta=diff[:,q]
                lo,hi=np.percentile(delta[np.random.default_rng(261).integers(n,size=(10000,n))].mean(1),[2.5,97.5])
                print(kind,m,'minus',b,[0,4,8,16,24,32,48,64,80][q],np.round([delta.mean(),lo,hi],3),'wins',sum(delta<0))
    return a
a=summary('test',12)
b=summary('matched',8)
fig,axes=plt.subplots(1,2,figsize=(9.5,4.9),sharey=True)
fig.subplots_adjust(top=.75,bottom=.23,left=.085,right=.97,wspace=.1)
fig.text(.026,.925,'How quickly does each field adapt?',weight='bold',size=17)
fig.text(.026,.85,'Identical starting predictors in each run. Lower relative prediction error is better.',size=11)
for i,(k,title) in enumerate([('patches','Shifted patches'),('curved','Rotated curved regions')]):
    ax=axes[i]
    for mode,col,label in [('direct','#b05c10','Current predictors'),('both','#7251a2','Error + slow memory'),('error','#478fc2','Error only'),('signed','#006953','Signed error memory')]:
        y=b['matched_'+k,mode].mean(0)
        ax.plot([0,4,8,16,24,32,48,64,80],y,color=col,label=label,marker='o',ms=3,lw=2)
    ax.set_title(title,loc='left',size=12,weight='bold')
    ax.set(xlim=(-1,81),xticks=[0,16,32,48,64,80],xlabel='Updates since change')
    ax.grid(axis='y',alpha=.23);ax.spines[['top','right']].set_visible(False)
axes[0].set_ylabel('Relative error (%)')
fig.legend(*axes[0].get_legend_handles_labels(),loc='lower center',ncol=4,frameon=False,fontsize=9,bbox_to_anchor=(.5,.015))
fig.savefig('adaptation.png',dpi=165)
