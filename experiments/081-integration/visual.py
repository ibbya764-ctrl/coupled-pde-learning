import matplotlib.pyplot as plt
from matplotlib.colors import Normalize
import numpy as np
fig,axes=plt.subplots(2,4,figsize=(10.5,5.9),layout='constrained')
for col,name in enumerate(['smooth','local','integrated','oracle']):
 f=np.load('fresh_'+name+'.npz')
 for row,x in enumerate([f['d'],f['pred']]):
    ax=axes[row,col]
    im=ax.imshow(x,cmap='viridis' if row==0 else 'RdBu_r',norm=Normalize(.065,.39) if row==0 else Normalize(-3,3),interpolation='nearest')
    ax.set_xticks([]);ax.set_yticks([])
    if not col:ax.set_ylabel(['Propagation coefficient','Predicted height'][row])
    if col==3:fig.colorbar(im,ax=ax,shrink=.75)
    if row==0:ax.set_title(['Broad smoothing','Local learning','Adaptive + memory','True coefficient'][col])
    if row==1:ax.set_xlabel('Error %.1f%%'%(100*np.linalg.norm(x-f['actual'])/np.linalg.norm(f['actual'])))
fig.suptitle('What happens at a sharp boundary?',fontsize=16,weight='bold')
fig.supxlabel('One returning scene, run 1 • 12 steps ahead • even the true coefficient starts from noisy frames',fontsize=10)
fig.savefig('boundaries.png',dpi=165);fig.savefig('preview.png',dpi=75)
