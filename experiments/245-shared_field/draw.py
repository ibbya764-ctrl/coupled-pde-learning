import numpy as np,matplotlib.pyplot as plt
E=np.eye(4).reshape(4,2,2)
truth=(E[None,:,:,:]@E[:,None,:,:]).reshape(16,4)
fig,ax=plt.subplots(1,3,figsize=(10,5.3))
fig.subplots_adjust(left=.075,right=.965,top=.68,bottom=.20,wspace=.3)
fig.text(.06,.9,'Which products did the field learn to use?',fontsize=17,weight='bold',color='#182f43')
fig.text(.06,.806,'Each square represents one of the 16 possible input products. Colour shows its weight in the first output entry.',size=10)
for a,V,title in zip(ax,[truth,np.load('field.npy').mean(0),np.load('shuffled.npy').mean(0)],['Exact composition','Learned field','Shuffled training']):
 mat=V[:,0].reshape(4,4)
 a.imshow(mat,cmap='RdBu',vmin=-1,vmax=1)
 for i in range(4):
    for j in range(4):
        x=mat[i,j]
        a.text(j,i,f'{x:.2f}' if abs(x)>=.005 else '0',ha='center',va='center',color='white' if abs(x)>.55 else '#193049',fontsize=10)
 a.set_xticks(range(4),['B₁₁','B₁₂','B₂₁','B₂₂']);a.set_yticks(range(4),['A₁₁','A₁₂','A₂₁','A₂₂'])
 a.spines[:].set_visible(False);a.tick_params(length=0);a.set_title(title,fontsize=11,pad=7)
fig.text(.06,.063,'First run, averaged across 256 sites. The exact first entry of BA is A₁₁ B₁₁ + A₂₁ B₁₂. Values rounded to two decimals.',size=10)
fig.savefig('learned_operation.png',dpi=165)
fig.savefig('preview.png',dpi=80)
