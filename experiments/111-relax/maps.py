import matplotlib.pyplot as plt,numpy as np
fig,axes=plt.subplots(3,3,figsize=(7.4,7.6),layout='constrained')
for i,name in enumerate(['half','irregular','wave']):
    data=np.load(name+'.npz')
    for j,key in enumerate(['truth','smooth','guard']):
        a=axes[i,j]
        im=a.imshow(data[key],interpolation='nearest',vmin=0,vmax=1,cmap='viridis')
        a.set_xticks([]);a.set_yticks([])
        if i==0:a.set_title(['True mixture','Uniform diffusion','Adaptive links'][j])
        if j==0:a.set_ylabel(['Two halves','Irregular regions','Gradual variation'][i])
fig.colorbar(im,ax=axes,shrink=.7,label='Fraction of diagonal coupling')
fig.suptitle('Combining two learned rules from four frames',weight='bold',fontsize=15)
fig.supxlabel('First test movie on the first layout. Purple is axial and yellow is diagonal.',fontsize=10)
fig.savefig('rule_mixtures.png',dpi=155);fig.savefig('preview.png',dpi=65)
