from flow import *
import matplotlib.pyplot as plt
e=np.load('example.npz');net=Transport(e['a'],e['b'])
fig,axes=plt.subplots(1,2,figsize=(9,4.5),sharey=True,sharex=True)
for ax,mode,title in zip(axes,['affine','local'],['One global rule','Local rules']):
    ax.scatter(*e['a'].T,color='#bccbda',s=8,label='Observed coordinates')
    z=e['z'][:1];p=[z[0]]
    for i in range(16):
        z=net.apply(z,mode);p.append(z[0])
    x,y=np.array(p).T
    ax.plot(x,y,'o-',lw=1.7,color='#00786a',ms=4,label='Predicted journey')
    ax.scatter(x[0],y[0],marker='o',color='#b95117',s=58,zorder=3,label='Start')
    ax.scatter(x[-1],y[-1],marker='x',s=70,color='#252134',zorder=4,label='After 16 steps')
    ax.set_title(title,weight='bold');ax.set_aspect('equal',adjustable='box')
    ax.spines[['top','right']].set_visible(False)
    ax.set_xlabel('Coordinate 1')
axes[0].set_ylabel('Coordinate 2')
fig.legend(*axes[0].get_legend_handles_labels(),loc='lower center',ncol=4,frameon=False,fontsize=9)
fig.suptitle('Repeating a learned step around a variable-speed path',weight='bold',fontsize=14)
fig.tight_layout(rect=[0,.08,1,.98]);fig.savefig('journey.png',dpi=160);fig.savefig('small.png',dpi=80)
