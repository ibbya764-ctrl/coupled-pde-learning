import numpy as np,pandas as pd,matplotlib.pyplot as plt
d=pd.read_csv('confirm.csv')
fig,axes=plt.subplots(1,2,figsize=(10,4.9))
fig.subplots_adjust(top=.78,bottom=.24,left=.08,right=.96,wspace=.15)
for a,case,title in zip(axes,['mirror','regular'],['Mirrored transformations','Original test transformations']):
    for method,color,label,style in [('random','#8c97a8','Random','-'),('disagreement','#b65731','Local disagreement','-'),('static','#564499','Fixed coverage ranking','--'),('coverage','#007368','Updated coverage ranking','-')]:
        m=d[(d.case==case)&(d.method==method)].groupby('budget').success.mean()*100
        a.plot(m.index,m.values,marker='o',linewidth=2,ls=style,c=color,label=label)
    a.spines[['right','top']].set_visible(False);a.set_xticks([0,4,8,16]);a.set_ylim(0,105);a.set_title(title,fontsize=12)
    a.set_xlabel('Additional experiments');a.grid(axis='y',alpha=.19)
axes[0].set_ylabel('Inverses passing the external test (%)')
fig.legend(*axes[0].get_legend_handles_labels(),loc='lower center',ncol=4,frameon=False,fontsize=9)
fig.suptitle('Where the field practises changes what it can undo',fontsize=15,weight='bold',y=.96)
fig.savefig('inverse_tests.png',dpi=155);fig.savefig('small.png',dpi=70)
