from fresh_report import *
import matplotlib.pyplot as plt
fig,axes=plt.subplots(1,2,figsize=(9,4.7),sharey=True)
fig.subplots_adjust(left=.264,right=.96,top=.72,bottom=.19,wspace=.13)
fig.text(.04,.895,'What does a fixed memory field retain?',size=17,weight='bold')
fig.text(.04,.804,'Error after one observation in 16 new worlds. Each small dot is one world. Diamonds show means.',size=10)
for ax,measure,title in zip(axes,[0,4],['Returning rule','Physical wave forecast']):
 for j,k in enumerate(models):
    c='#00786b' if k=='smooth' else '#415e82'
    X=v[k][:,measure]
    ax.scatter(X,j+np.linspace(-.13,.13,16),s=15,color=c,alpha=.4,edgecolor='none')
    ax.scatter(X.mean(),j,marker='D',color=c,s=64,edgecolor='white',zorder=3)
 ax.set_title(title,fontsize=11,pad=10)
 ax.grid(axis='x',alpha=.2)
 ax.spines[:].set_visible(False)
 ax.tick_params(length=0,pad=6)
 ax.set_xlabel('Relative error (%)')
 ax.set_yticks(range(6),names)
 ax.set_ylim(5.55,-.55)
axes[0].get_yticklabels()[4].set_color('#00786b')
fig.savefig('memory_field.png',dpi=190)
fig.savefig('preview.png',dpi=80)
