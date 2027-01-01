import numpy as np,matplotlib.pyplot as plt
from readout import read
fig=plt.figure(figsize=(9,5.8))
gs=fig.add_gridspec(2,4,height_ratios=[1,1.28],left=.085,right=.965,bottom=.11,top=.83,hspace=.53,wspace=.38)
fig.text(.04,.934,'What can one number per site recover?',weight='bold',fontsize=17)
fig.text(.04,.88,'Both matrix fields are frozen. Each local scalar starts again at zero.',fontsize=11)
A=np.load('remix_freeze_501.npy')
sign=np.sign(np.corrcoef(*A[-1])[0,1])
for i,(v,title) in enumerate(zip([2*A[-1,0]-1,*[sign*A[j,1]/1.7 for j in (10,11,17)]],['New arrangement','4 updates','8 updates','80 updates'])):
    ax=fig.add_subplot(gs[0,i]);ax.imshow(v.reshape(16,16),vmin=-1,vmax=1,cmap='BrBG');ax.axis('off');ax.set_title(title,fontsize=10)
ax=fig.add_subplot(gs[1,:2])
c,a=np.load('ramp_freeze_501.npy')[-1]
ax.scatter(c,a*np.sign(np.corrcoef(c,a)[0,1]),alpha=.3,s=12,color='#006959')
ax.set(xlabel='Unseen wave speed',ylabel='Local scalar')
ax.set_title('Intermediate speeds · one run',size=11)
bx=fig.add_subplot(gs[1,2:])
for (k,m,d,g),v in read('transfer').items():
    if m=='freeze':
        bx.plot([0,4,8,16,24,32,48,64,80],100*v.mean(0)[:,0],marker='o',ms=4,label='Two familiar speeds' if k=='remix' else '16 unseen speeds',color='#006959' if k=='remix' else '#b35a1c')
bx.set(xlabel='Updates after reset',ylabel='Relative error (%)',ylim=(0,70))
bx.set_title('Prediction error · eight runs',size=11)
bx.legend(frameon=False,fontsize=9)
for a in (ax,bx):a.spines[['right','top']].set_visible(False)
fig.savefig('scalar_reuse.png',dpi=180)
fig.savefig('preview.png',dpi=85)
