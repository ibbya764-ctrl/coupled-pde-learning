import numpy as np,matplotlib.pyplot as plt
fig,ax=plt.subplots(1,3,figsize=(10,4))
fig.subplots_adjust(left=.035,right=.965,bottom=.21,top=.71,wspace=.18)
fig.text(.035,.9,'Does the learned representation close into a loop?',size=17,weight='bold')
fig.text(.035,.79,'Each dot is one site after adaptation. Colour shows the hidden shift, used only for display.',size=11)
for a,k,title in zip(ax,['arc','loop','isolated'],['Half turn','Full turn','Full turn, diffusion off']):
    data=np.load(f'codes_801_{k}_4.npz')
    y=(data['z']-data['a'].mean(0))@data['Q'].T
    im=a.scatter(*y[:,:2].T,c=data['te'][:,0],s=33,cmap='viridis',vmin=0,vmax=np.pi*2,lw=.4,edgecolor='white')
    a.set_aspect('equal',adjustable='datalim');a.set_title(title,weight='bold',fontsize=11);a.axis('off')
bar=fig.colorbar(im,cax=fig.add_axes([.15,.121,.7,.024]),orientation='horizontal',ticks=np.arange(5)*np.pi/2)
bar.ax.set_xticklabels(['0°','90°','180°','270°','360°'])
fig.text(.035,.013,'Seed 801. Each panel uses its own first two training principal components and scale.',size=9)
fig.savefig('phase_loops.png',dpi=175)
fig.savefig('preview.png',dpi=80)
