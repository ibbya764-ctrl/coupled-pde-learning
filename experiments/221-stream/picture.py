from learner import *
import matplotlib.pyplot as plt
d=np.load('mixed1.npz');z=d['z']
# Sign of determinant unchanged by change of basis
t=next(i for i,a in enumerate(d['A'][N:],N) if np.prod(np.linalg.det(a))<0)
true=np.linalg.det(d['A'][t,d['region']])
fig,axes=plt.subplots(1,4,figsize=(10,4))
fig.subplots_adjust(left=.035,right=.965,top=.71,bottom=.16,wspace=.1)
fig.text(.035,.88,'Can the field tell a rotation from a reflection?',fontsize=17,weight='bold')
fig.text(.035,.78,'Blue preserves orientation. Red reverses it. White means a determinant close to zero.',fontsize=11)
for ax,title,x in zip(axes,['Hidden rule','Isolated sites','Spatial diffusion','One shared rule'],[true]+[np.linalg.det(relation(z[t:t+1],z[t+1:t+2],m)[0]) for m in ('alone','field','global')]):
    ax.imshow(x.reshape(16,16),vmin=-1,vmax=1,cmap='RdBu',interpolation='nearest')
    ax.axis('off');ax.set_title(title,fontsize=11)
fig.text(.035,.06,f'Mixed environment, run 1. First test transition with opposing orientations (step {t+1}). Colours clipped at ±1.',fontsize=10)
fig.savefig('orientation.png',dpi=180)
fig.savefig('check.png',dpi=70)
