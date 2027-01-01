from stats import *
import matplotlib.pyplot as plt
d=load('consolidated')
fig,ax=plt.subplots(figsize=(8,4.6))
fig.subplots_adjust(top=.75,left=.1,right=.94,bottom=.18)
fig.text(.07,.9,'How quickly does a returning rule become useful?',fontsize=16,weight='bold')
fig.text(.07,.805,'Mean prediction error across 16 runs, after the first evidence of a familiar rule',fontsize=10)
for m,c,name in [('limited','#9c5743','Last 12 fields'),('sparse','#6e68a5','Every fourth field'),('growing','#00796f','Full history')]:
    a=np.array([list(val(d,m,'repeat',k).values()) for k in range(1,6)])
    ax.plot(range(1,6),a.mean(1),color=c,lw=2.7,marker='o',label=name)
ax.legend(frameon=False,fontsize=9)
ax.set(ylim=(20,35),yticks=range(20,36,5),yticklabels=['20%','25%','30%','35%'],xticks=range(1,6),xlabel='Transitions already observed since the rule returned')
ax.grid(axis='y',alpha=.25)
ax.spines[:].set_visible(False)
ax.tick_params(length=0,pad=6)
fig.savefig('returning_rules.png',dpi=175)
fig.savefig('small.png',dpi=78)
