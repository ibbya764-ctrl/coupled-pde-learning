import numpy as np, matplotlib.pyplot as plt
fig,axes=plt.subplots(2,4,figsize=(10,5.4),layout='constrained')
for i,case in enumerate(['reversed','moved']):
    data=np.load('map_'+case+'.npz')
    for j,key in enumerate(['truth','fixed','paths','guard']):
        a=axes[i,j];im=a.imshow(data[key],interpolation='nearest',cmap='viridis',vmin=0,vmax=1)
        a.set_xticks([]);a.set_yticks([])
        if not i:a.set_title(['True strength','Fixed diffusion','Stored links','Links with veto'][j])
        if not j:a.set_ylabel(['Values reversed','Boundaries moved'][i])
fig.colorbar(im,ax=axes,shrink=.75,label='Feedback strength')
fig.suptitle('Reusing connections after the field changes',weight='bold',fontsize=16)
fig.supxlabel('First test movie on layout 1. Each estimate uses four observed frames.',fontsize=10)
fig.savefig('connections.png',dpi=150);fig.savefig('small.png',dpi=70)
