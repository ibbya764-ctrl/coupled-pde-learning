from expanded import world,names
import matplotlib.pyplot as plt
import numpy as np
d=np.load('hidden.npz')
label,_,(X,Y,Z,W)=world(33)
assert np.array_equal(d['label'],label)
fig,axs=plt.subplots(2,3,figsize=(8.2,5.9))
fig.subplots_adjust(left=.11,right=.98,bottom=.15,top=.78,wspace=.05,hspace=.1)
fig.text(.06,.91,'What survives in the learned coordinates?',size=17,weight='bold')
fig.text(.06,.84,'Two leading directions at one site per family, evaluated on 1,024 fresh observations.',size=10)
for j,title in enumerate(['Line','Circle','Filled disc']):
 i=np.flatnonzero(label==j);i=i[len(i)//2]
 for row,(data,color) in enumerate([(X[i],'#657894'),(X[i]@d['A'][i],'#007864')]):
    ax=axs[row,j];z=data-data.mean(0)
    u,s,v=np.linalg.svd(z,full_matrices=False)
    q=u[:,:2]*s[:2];q/=np.std(q[:,0])
    ax.scatter(*q.T,s=4,alpha=.4,color=color,linewidth=0)
    ax.set_aspect('equal');ax.set_xlim(-3.8,3.8);ax.set_ylim(-3.2,3.2)
    ax.set_xticks([]);ax.set_yticks([]);ax.set_facecolor('#f4f7f8')
    ax.spines[:].set_visible(False)
    if not row:ax.set_title(title,size=11)
    if j==0:ax.set_ylabel(['Sensor data','Hidden field'][row],fontsize=11)
fig.text(.06,.06,'Run 33, band layout. Each panel uses its own principal axes and a common scale for both axes.',fontsize=9)
fig.savefig('coordinates.png',dpi=175);fig.savefig('small.png',dpi=85)
