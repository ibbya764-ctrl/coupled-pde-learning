import numpy as np,csv
import matplotlib.pyplot as plt
rows=list(csv.DictReader(open('results.csv')))
assert len(rows)==12*3*6*6
def score(n,k,r,t=80):
    v=[x for x in rows if [int(x[j]) for j in ['speeds','channels','rank','step']]==[n,k,r,t]]
    assert [int(x['seed']) for x in v]==list(range(701,713))
    return np.array([float(x['err']) for x in v])*100
def ci(a):
    return np.round([a.mean(),*np.percentile(a[np.random.default_rng(269).integers(12,size=(10000,12))].mean(1),[2.5,97.5]),sum(a>0)],3)
def means(x,c):return np.array([x[c==v].mean(0) for v in np.unique(c)])
for n in (2,5,-5):
    for k,r in [(1,1),(2,2),(4,1),(4,2),(4,4)]:
        print(n,k,r,'0 8 16 80',np.round([score(n,k,r,t).mean() for t in (0,8,16,80)],3))
    print('1 minus 2 channels',ci(score(n,1,1)-score(n,2,2)))
    print('4 channels rank 1 minus rank 2',ci(score(n,4,1)-score(n,4,2)))
    stats=[]
    for seed in range(701,713):
        d=np.load(f'codes_{seed}_{n}_4.npz')
        a=d['a'];z=d['z']
        def variance(x):
            s=np.linalg.svd(x-x.mean(0),compute_uv=False)
            return 100*s**2/(s@s)
        stats.append([*variance(a),*variance(means(z,d['te']))])
    print('train variance and test centroid variance',np.mean(stats,0).round(3))
    print('test centroid variance outside line range',np.round(100-np.percentile(np.array(stats)[:,4],[100,0]),3))
fig,axs=plt.subplots(1,2,figsize=(9,4.45),sharey=True,sharex=True)
fig.subplots_adjust(left=.09,right=.975,top=.74,bottom=.25,wspace=.11)
fig.text(.04,.905,'One changing quantity, two learned shapes',fontsize=17,weight='bold')
fig.text(.04,.823,'Same four fields and training settings. Each point averages sites at one parameter value.',fontsize=10)
for ax,n,title in zip(axs,[5,-5],['Travelling waves','Linear mixture of endpoint waves']):
    d=np.load(f'codes_701_{n}_4.npz')
    for key,c,col,m,size,label in [('z','te','#067876','o',32,'16 new values'),('a','tr','#cd6327','D',48,'5 training values')]:
        x=means((d[key]-d['a'].mean(0))@d['Q'].T,d[c])
        if key=='z':ax.plot(*x[:,:2].T,color=col,lw=1,alpha=.6)
        ax.scatter(*x[:,:2].T,color=col,s=size,marker=m,label=label,edgecolors='white',lw=.65,zorder=3)
    ax.set_title(title,loc='left',fontsize=11,weight='bold')
    ax.set(xlim=(-2,2),ylim=(-1,1),xlabel='First principal component')
    ax.grid(alpha=.2);ax.spines[['right','top']].set_visible(False)
axs[0].set_ylabel('Second principal component')
fig.legend(*axs[0].get_legend_handles_labels(),loc='lower center',ncol=2,frameon=False)
fig.savefig('wave_curve.png',dpi=180)
fig.savefig('preview.png',dpi=82)
