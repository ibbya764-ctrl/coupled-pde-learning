import numpy as np, csv, matplotlib.pyplot as plt
a=np.loadtxt('traces.csv',skiprows=1,delimiter=',').reshape(16,-1,6)
rows=list(csv.DictReader(open('evaluation.csv')))
def score(m):return 100*np.array([float(x['repeat']) for x in rows if x['name']==m])
fig,(ax,bx)=plt.subplots(1,2,figsize=(10,4.7))
fig.subplots_adjust(top=.69,bottom=.22,left=.08,right=.97,wspace=.58)
fig.text(.05,.9,'Which memories connect, and does recall improve?',size=17,weight='bold',color='#132f40')
fig.text(.05,.81,'Sixteen fresh wave simulations. The baseline already shares information across neighbouring physical sites.',fontsize=10)
for key,c,label in [(5,'#60758e','All occupied pairs'),(4,'#087668','Linked pairs, weighted')]:
 ax.plot(a[0,2:,1],a[:,2:,key].mean(0),lw=2.8,color=c,label=label)
ax.legend(frameon=False,fontsize=9,loc='center right')
ax.set(ylim=(0,2),xlabel='Observed transitions',ylabel='Distance between stored maps')
ax.set_title('Memory similarity',fontsize=12)
for j,m in enumerate(['history','history_write','wide','permuted']):
    delta=score('base')-score(m)
    c='#087668' if j<2 else '#60758e'
    bx.scatter(delta,j+np.linspace(-.13,.13,16),s=16,color=c,alpha=.5,linewidths=0)
    bx.scatter(delta.mean(),j,marker='D',s=65,color=c,edgecolor='white',zorder=3)
bx.set_yticks(range(4),['Learned read','Learned write','40 locations','Shuffled read'])
bx.axvline(0,color='#343b44',lw=1,ls='--')
bx.set_ylim(3.5,-.5);bx.set_title('Reduction in recall error',fontsize=12)
bx.set_xlabel('Percentage points above baseline')
for x in [ax,bx]:
 x.grid(axis='y',alpha=.15);x.spines[:].set_visible(False);x.tick_params(length=0,pad=5)
fig.text(.05,.035,'Smaller distances indicate more similar maps. Each dot represents one world. Diamonds show means. Positive values favour the alternative.',fontsize=9)
fig.savefig('memory_links.png',dpi=175);fig.savefig('preview.png',dpi=80)
