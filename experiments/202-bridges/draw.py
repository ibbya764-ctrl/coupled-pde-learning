import numpy as np,matplotlib.pyplot as plt
from active import *
from matplotlib.patches import Patch
from matplotlib.colors import ListedColormap
from matplotlib.patches import Polygon
net=np.load('cache1curved.npz');ix,M,P=net['ix'],net['W'],net['perm']
r=np.random.default_rng(2060001)
r.random((2,16,16))
offset=tuple(r.integers(16,size=2))
mask=np.zeros((2,16,16),bool);mask[:,:6,:6]=True
mask=np.roll(mask,offset,(1,2)).reshape(2,256)[:,P]
I,W=observed(mask,ix,M);routes=discover(I,W)
tie=np.random.default_rng(600).random((12,2,256))
def policy(name):
    hide=mask.copy()
    if name=='random':hide &= ~options(I,W,routes,12,tie[0])['random']
    elif name=='boundary':
        for k in range(12):
            J,_=complete(*observed(hide,ix,M),routes)
            incident=(J>=0).sum(0)+np.bincount(J[J>=0],minlength=256)
            s=10*(J<0)+incident[None,:]+.01*tie[k]
            hide.ravel()[np.argmax(np.where(hide,s,-np.inf))]=False
    J,_=complete(*observed(hide,ix,M),routes)
    labels=np.where(J<0,0,np.where(hide,1,2))
    grid=labels[:,np.argsort(P)].reshape(2,16,16)
    return np.stack([np.roll(grid[j],tuple(-n for n in offset),(0,1))[:6,:6] for j in range(2)])
colors=['#e0e6ea','#087b73','#db762c']
fig,axes=plt.subplots(1,3,figsize=(9.4,4))
for ax,method,title in zip(axes,['none','random','boundary'],['No observations added','12 random observations','12 boundary observations']):
    z=policy(method)
    for i in range(6):
        for j in range(6):
            for k in [0,1]:
                pts=[(i,j),(i+1,j+1),(i+1-k,j+k)]
                ax.add_patch(Polygon(pts,facecolor=colors[z[k,i,j]],edgecolor='white',linewidth=1))
    ax.set_xlim(0,6);ax.set_ylim(0,6);ax.set_aspect('equal');ax.axis('off')
    ax.set_title(title,weight='bold',fontsize=11)
    ax.text(.5,-.09,f'{(z>0).sum()} of 72 links located',transform=ax.transAxes,ha='center')
fig.legend(handles=[Patch(color=c,label=l) for c,l in zip(colors,['Unresolved','Inferred from routes','Directly observed'])],loc='lower center',ncol=3,frameon=False)
fig.tight_layout(rect=(0,.09,1,1))
fig.savefig('patch.png',dpi=170);fig.savefig('small.png',dpi=85)
