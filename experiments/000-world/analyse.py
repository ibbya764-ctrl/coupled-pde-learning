from world import *
import matplotlib.pyplot as plt
def read(key):return [r for i in range(12) for r in csv.reader(open(key+str(i)+'.csv'))]
def summary(key,idx):
 rows=read(key);means={}
 for name in dict.fromkeys(r[idx] for r in rows):
    group=np.array([r[idx+1:] for r in rows if r[idx]==name],float).reshape(12,-1,len(rows[0])-idx-1)
    means[name]=group.mean(1)
    print(name,means[name].mean(0).round(5))
    if key=='events':print('   capture before and after switch',group[:,:120,2].mean().round(4),group[:,120:,2].mean().round(4))
 for name in ['fixed','uniform','decay','velocity']:
    diff=means['plastic']-means[name]
    d=diff[:,2 if key=='events' else 0]
    print('plastic minus',name,d.mean(),np.quantile(d[np.random.default_rng(12).integers(0,12,(10000,12))].mean(1),[.025,.975]))
summary('events',3)
a=np.array(read('links'),float).reshape(12,96,5)
for t in [47,95]:print('structure',a[:,t,2:].mean(0),np.sum((a[:,t,2]-a[:,t,3])*(1 if t==47 else -1)>0))
fig,axes=plt.subplots(1,3,figsize=(11,3.6),gridspec_kw={'width_ratios':[1,1,1.55]},layout='constrained')
for ax,m,title in zip(axes,np.load('geometry.npz')['maps'][1:],['Before reversal','After retraining']):
 for k,c in enumerate(['#037875','#ce4c27']):
    y,x=np.where(m[k])
    ax.quiver(x,y,np.ones_like(x)*(1-k),np.ones_like(y)*k,angles='xy',scale_units='xy',scale=1,color=c,width=.005,headlength=0,headwidth=0,headaxislength=0)
 ax.axvline(15.5,c='gray',ls=':');ax.set(xlim=(-1,32),ylim=(-1,32),aspect='equal',xticks=[],yticks=[],title=title)
ax=axes[2]
for j,c,name in [(2,'#233581','Left region'),(3,'#ad3971','Right region')]:
 ax.plot(a[0,:,1],a[:,:,j].mean(0),label=name,color=c)
ax.axvline(240,color='gray',ls=':');ax.axhline(0,color='gray',lw=.6)
ax.set(title='Mean orientation across 12 runs',xlabel='Training pairs',ylabel='Vertical  ←  0  →  Horizontal')
ax.legend(fontsize=8)
fig.supxlabel('Example geometry   /   Teal links are horizontal. Orange links are vertical.',fontsize=10)
fig.savefig('regions.png',dpi=160)
summary('chase',2)
