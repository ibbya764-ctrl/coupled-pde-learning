import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection
from summary import load
import numpy as np
d=np.load('map.npz')
fig,axs=plt.subplots(1,3,figsize=(11.4,4.1),layout='constrained')
def edges(z):
 z=z.reshape(16,16)
 e=[]
 for y,x in np.ndindex(z.shape):
    if x<15 and z[y,x]!=z[y,x+1]:e.append(((x+1,y),(x+1,y+1)))
    if y<15 and z[y,x]!=z[y+1,x]:e.append(((x,y+1),(x+1,y+1)))
 return set(e)
a,b=edges(d['truth']),edges(d['labels'])
for ax,L,title in zip(axs,[d['truth'],d['labels'],d['labels']],['Hidden regions','Learned regions','Boundary errors']):
 ax.set(xlim=(0,16),ylim=(16,0),xticks=[],yticks=[])
 ax.set_aspect('equal')
 ax.set_title(title,loc='left',fontsize=13)
 ax.set_facecolor('#edf4f7')
 if ax!=axs[-1]:ax.add_collection(LineCollection(list(edges(L)),colors='#164059',linewidths=1.8))
 else:
    ax.add_collection(LineCollection(list(a&b),colors='#bbcad1',linewidths=1.4))
    for e,c in [(a-b,'#ce4f16'),(b-a,'#6338ab')]:
        ax.add_collection(LineCollection(list(e),colors=c,linewidths=3))
axs[2].set_xlabel(f'{len(a-b)} missed (orange)  •  {len(b-a)} extra (purple)',fontsize=10)
fig.suptitle('Reconstructing hidden feedback regions from motion',fontsize=16,weight='bold')
fig.supxlabel('First integrated run • boundaries within the grid • periodic wrap edges omitted',fontsize=10)
fig.savefig('regions_learned.png',dpi=155)
fig.savefig('small.png',dpi=75)
