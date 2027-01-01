import numpy as np,matplotlib.pyplot as plt
fig,axs=plt.subplots(2,1,figsize=(9,4.6),sharex=True)
fig.subplots_adjust(top=.75,bottom=.15,left=.10,right=.97,hspace=.4)
fig.text(.07,.905,'How quickly does the field notice a new rule?',fontsize=17,weight='bold')
fig.text(.07,.81,'Blue shows the error after each observation. Orange lines mark hidden rule changes.',fontsize=11)
d=np.load('mixed1.npz');p=np.load('response1.npz')['P'][2];target=d['z'][1:]
for j,ax in enumerate(axs):
 mask=d['region']==j
 x=np.sqrt(((p-target)[:,mask]**2).sum((1,2))/(target[:,mask]**2).sum((1,2)))
 for t in np.where(d['change'][:,j])[0]:ax.axvline(t,color='#df772a',alpha=.85,lw=1.2)
 ax.plot(np.arange(len(x)),x,color='#185283',lw=1.5)
 ax.set(xlim=(16,191),ylim=(0,2.25),yticks=[0,1,2],yticklabels=['0','100%','200%'])
 ax.set_title('Region '+str(j+1),loc='left',fontsize=10)
 ax.spines[['top','right']].set_visible(False)
axs[1].set_xlabel('Transition index in run 1')
fig.savefig('rule_changes.png',dpi=165)
fig.savefig('small.png',dpi=70)
