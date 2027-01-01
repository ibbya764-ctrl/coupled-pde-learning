import pandas as pd,numpy as np, matplotlib.pyplot as plt,csv
from volume import basis
d=pd.read_csv('transfer.csv')
fig,(a,b)=plt.subplots(1,2,figsize=(10.6,4.6),layout='constrained')
c=np.array([list(map(float,v[4:])) for v in csv.reader(open('coeff.csv')) if v[1]=='3' and v[2]=='practised' and v[3]=='3'])
idx=basis(9,3)[0]
order=np.argsort(-abs(c.mean(0)))[:6]
names=[''.join('abcdefghi'[k] for k in idx[i]) for i in order]
v=c.mean(0)[order];bars=a.bar(names,v,color=np.where(v>0,'#00796c','#bd532b'))
a.bar_label(bars,fmt='%.3f',padding=3);a.set_ylim(-1.27,1.27);a.axhline(0,color='#354553',lw=.7)
a.set_title('Six largest cubic terms',weight='bold');a.set_xlabel('Matrix entries a through i in row order')
b.set_title('Correct orientation on fresh examples',weight='bold')
for i,case in enumerate(['normal','thin']):
    y=d[(d.method=='practised')&(d.case==case)].groupby('n').orientation.mean().values*100
    bars=b.bar(np.arange(2)+.36*(i-.5),y,.35,label=['Standard','Nearly flat'][i],color=['#00796c','#697992'][i])
    b.bar_label(bars,fmt='%.1f%%',padding=3)
b.set_ylim(0,124);b.set_xticks([0,1],['Triangles','Tetrahedra']);b.legend(frameon=False,ncols=2,loc='upper center')
for ax in (a,b):ax.spines[['right','top']].set_visible(False)
fig.supxlabel('Unrounded field outputs, averaged across 32 runs per dimension',fontsize=10)
fig.savefig('volume_results.png',dpi=160);fig.savefig('small.png',dpi=70)
