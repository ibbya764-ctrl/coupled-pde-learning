import numpy as np,matplotlib.pyplot as plt
m=np.load('example.npz')
fig,axes=plt.subplots(2,5,figsize=(12,5.6))
for j,(k,title) in enumerate(zip(['curve','arc','loop','disk','gap'],['Parabola','Open arc','Full loop','Filled ellipse','Small gap'])):
    p=m[k];v=m[k+'eig']
    for i,z in enumerate([p,v]):
        ax=axes[i,j];ax.scatter(*z.T,c=v[:,0],cmap='viridis',s=7,edgecolor='none')
        ax.set_xticks([]);ax.set_yticks([]);ax.set_box_aspect(1)
        for s in ax.spines.values():s.set_color('#e0e6ed')
        if not i:ax.set_title(title,weight='bold')
        if not j:ax.set_ylabel(['Wave coordinates','Diffusion coordinates'][i],fontsize=11)
fig.suptitle('What the wave model encodes and what a second analysis recovers',fontsize=15,weight='bold')
fig.tight_layout(rect=(0,.02,1,.94))
fig.savefig('wave_shapes.png',dpi=160);fig.savefig('preview.png',dpi=80)
