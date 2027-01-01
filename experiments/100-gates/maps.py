import numpy as np,matplotlib.pyplot as plt
fig,axes=plt.subplots(2,3,figsize=(8,5.1),layout='constrained')
for i,key in enumerate(['wave','stripe']):
    data=np.load(key+'.npz')
    for j,f in enumerate(['truth','raw','estimate']):
        ax=axes[i,j];im=ax.imshow(data[f],vmin=0,vmax=1,cmap='viridis',interpolation='nearest')
        ax.set_xticks([]);ax.set_yticks([])
        if i==0:ax.set_title(['True influence','Local estimate','After diffusion'][j])
        if j==0:ax.set_ylabel(['Gradual change','Narrow stripes'][i])
fig.colorbar(im,ax=axes,label='Strength of larger-scale feedback',shrink=.8)
fig.suptitle('What the field inferred from four frames',weight='bold',fontsize=15)
fig.savefig('feedback_maps.png',dpi=150)
