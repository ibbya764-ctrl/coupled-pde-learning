import numpy as np,matplotlib.pyplot as plt
from verify_scaled import evaluate
evaluate(1)
fig,axs=plt.subplots(1,3,figsize=(10,3.6))
for ax,(k,v,title) in zip(axs,[('curved','expected','Known rotation'),('curved','observed','Learned rotation'),('flat','observed','Flat control')]):
    H=np.load('scaled_checked_'+k+'.npz')[v]
    theta=np.degrees(np.arctan2(H[...,1,0]-H[...,0,1],H[...,0,0]+H[...,1,1]))
    im=ax.imshow(theta.T,origin='lower',cmap='RdBu_r',vmin=-11,vmax=11)
    ax.set_xticks([0,5,10,15]);ax.set_yticks([0,5,10,15])
    ax.set_title(title);ax.set_xlabel('Horizontal position')
axs[0].set_ylabel('Vertical position')
fig.suptitle('Rotation after travelling around one grid square',weight='bold',fontsize=14)
fig.subplots_adjust(top=.80,bottom=.17,left=.07,right=.88,wspace=.23)
fig.colorbar(im,cax=fig.add_axes([.9,.18,.015,.61]),label='Degrees')
fig.savefig('loops.png',dpi=160);fig.savefig('small.png',dpi=80)
