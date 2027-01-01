import numpy as np,csv
import matplotlib.pyplot as plt
cases=['0','1','double','point']
fig,axs=plt.subplots(1,4,figsize=(10,4.15))
fig.subplots_adjust(left=.055,right=.97,top=.74,bottom=.30,wspace=.18)
fig.text(.04,.905,'Where does the learned field bend?',fontsize=17,weight='bold')
fig.text(.04,.81,'Each cell shows the change in the learned signal space across one horizontal link.',size=11)
for ax,k,title in zip(axs,cases,['No reversal','One per row','Two per row','One link only']):
    A=[]
    for s in range(1101,1113):
        w=np.load(f'W_{s}_{k}_8.npy')
        v=np.linalg.svd(w,full_matrices=False)[2][:,:4].reshape(8,8,4,8)
        M=v@np.roll(v,-1,axis=1).swapaxes(-1,-2)
        A.append(np.degrees(np.arccos(np.linalg.svd(M,compute_uv=False)[...,-1].clip(0,1))))
    mean=np.mean(A,0)
    print(k,'angle by link',mean.mean(0).round(2),'max',mean.max())
    im=ax.imshow(mean,vmin=0,vmax=60,cmap='magma',interpolation='nearest')
    ax.set_title(title,size=11,weight='bold');ax.set_xticks([]);ax.set_yticks([])
    for x,y in ([(7,i) for i in range(8)] if k=='1' else [(j,i) for i in range(8) for j in (3,7)] if k=='double' else [(7,0)] if k=='point' else []):
        ax.scatter(x,y,color='cyan',s=15,edgecolors='black',linewidths=.5)
fig.colorbar(im,cax=fig.add_axes([.25,.20,.5,.035]),orientation='horizontal',ticks=[0,15,30,45,60],format='%d°')
fig.text(.055,.045,'Cyan dots mark imposed reversals. Colour shows the mean largest principal angle across 12 runs.',size=10)
fig.savefig('field_twist.png',dpi=175)
fig.savefig('preview.png',dpi=85)
r=list(csv.DictReader(open('defects.csv')))
for k in cases[2:]:
    a=np.array([[float(x[j]) for j in ['seam','other','loop','row0','squares','hflips']] for x in r if x['kind']==k])
    print(k,'edge other loop row0 squares hflips',a.mean(0).round(3))
