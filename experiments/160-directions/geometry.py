from learn import *
import matplotlib.pyplot as plt
m=np.load('model1.npz')
w,B=m['w'],m['B']
assert len(B)==2
r=np.random.default_rng(950111)
c,d=np.meshgrid(np.linspace(.65,1.35,7),np.linspace(-.25,.25,5))
cs=np.repeat(c.ravel(),16).reshape(-1,16)
ds=np.repeat(d.ravel(),16).reshape(-1,16)
x,y,*_=sample(r,cs,ds)
z=infer(x,y,w,B,8).mean((1,2)).reshape(5,7,2)
fig,ax=plt.subplots(figsize=(7.2,4.9))
for col in z.transpose(1,0,2):ax.plot(*col.T,color='#94a9bc',lw=1.2)
for i,line in enumerate(z):
    ax.plot(*line.T,'o-',color=plt.cm.viridis(.1+.19*i),ms=5,label=f'{d[i,0]:+.3f}')
ax.set_xlabel('Learned coordinate 1');ax.set_ylabel('Learned coordinate 2')
ax.legend(title='Drift',loc='center left',bbox_to_anchor=(1.01,.5),frameon=False)
ax.set_title('How the field represents 35 wave conditions',loc='left',weight='bold',pad=14)
ax.spines[['top','right']].set_visible(False)
fig.text(.12,.04,'Each coloured line varies speed from 0.65 to 1.35 at fixed drift. Grey lines connect equal speeds.',fontsize=9)
fig.tight_layout(rect=(0,.07,1,1))
fig.savefig('wave_coordinates.png',dpi=160);fig.savefig('preview.png',dpi=80)
