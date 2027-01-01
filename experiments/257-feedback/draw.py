from feedback import *
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection
fig,axes=plt.subplots(2,4,figsize=(9.1,5.8))
fig.subplots_adjust(left=.115,right=.97,bottom=.13,top=.76,wspace=.12,hspace=.14)
fig.text(.045,.92,'Do the learned connections follow a moving boundary?',fontsize=16,weight='bold')
fig.text(.045,.843,'Darker lines show where the field limits sharing. Only the first column uses the true wave speeds.',fontsize=10)
for row,kind in enumerate(['bands','patches']):
    reg=[data[-1].reshape(16,16) for data in world(11,kind)]
    G=np.load(kind+'.npy')
    for col,ax in enumerate(axes[row]):
        if col==0:
            ax.imshow(reg[1],cmap='Blues',vmin=-.35,vmax=1.25)
            ax.set_ylabel(['Bands','Patches'][row],fontsize=11)
        else:
            m=G[[0,81,97,161][col]].reshape(2,16,16)
            seg=[];colour=[]
            for i in range(16):
                for j in range(16):
                    for a in (0,1):
                        z=1-m[a,i,j]
                        if a==0:seg.append([(j-.5,i+.5),(j+.5,i+.5)])
                        else:seg.append([(j+.5,i-.5),(j+.5,i+.5)])
                        colour.append([.04,.31,.35,z])
            ax.add_collection(LineCollection(seg,colors=colour,linewidths=2.1))
            ax.set_facecolor('#eef4f4')
            ax.set(xlim=(-.5,15.5),ylim=(15.5,-.5),aspect='equal')
        if row==0:ax.set_title(['New speed map','At the switch','16 updates later','80 updates later'][col],size=10)
        ax.set_xticks([]);ax.set_yticks([]);ax.spines[:].set_visible(False)
fig.text(.045,.046,'One simulation (seed 11). The grid wraps around, so an edge can connect opposite sides.',fontsize=9)
fig.savefig('moving_boundaries.png',dpi=180)
fig.savefig('preview.png',dpi=85)
