import numpy as np,pandas as pd,matplotlib.pyplot as plt
d=pd.read_csv('refined.csv')
fig,(l,r)=plt.subplots(1,2,figsize=(10.6,4.5),layout='constrained')
names='aa bb cc dd ab ac ad bc bd cd'.split()
m=d[d.method=='repaired'][names].mean()
labels=['a²','b²','c²','d²','ab','ac','ad','bc','bd','cd']
l.bar(labels,m,color=['#899eae']*6+['#00766e','#b55735']+['#899eae']*2)
l.axhline(0,c='black',lw=.6);l.set_ylim(-1.25,1.25)
l.text(6,1.06,'+0.992',ha='center',weight='bold',color='#00766e')
l.text(7,-1.16,'−0.985',ha='center',weight='bold',color='#b55735')
l.set_title('Learned coefficients before rounding',weight='bold')
v=d.groupby('method').error.mean()[['initial','imagined','measured','repaired']]*100
b=r.barh(['Initial score','Internal practice','64 observed pairs','16 probes + practice'],v,color=['#899eae','#899eae','#486489','#00766e'])
r.invert_yaxis();r.set_xlim(0,24);r.bar_label(b,fmt='%.2f%%',padding=3)
r.set_title('Error against the determinant',weight='bold')
for a in (l,r):a.spines[['top','right']].set_visible(False)
fig.supxlabel('Means across 32 independently trained fields. The two panels use the original matrix coordinates for evaluation.',fontsize=10)
fig.savefig('learned_invariant.png',dpi=160);fig.savefig('small.png',dpi=70)
