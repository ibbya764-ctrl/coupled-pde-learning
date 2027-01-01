import numpy as np,pandas as pd,matplotlib.pyplot as plt
a=pd.read_csv('growth.csv');b=pd.read_csv('metric.csv')
fig,(l,r)=plt.subplots(1,2,figsize=(10.8,4.7),layout='constrained')
p=a.pivot_table(index='case',columns='method',values='value')
for name,color,y in [('all','#08796c',3),('original','#a0401a',-5)]:
    v=100*p.loc[name,['stage'+str(i) for i in range(4)]].values
    l.plot(np.arange(1,5),v,marker='o',color=color,lw=2.5,label='All four effects' if name=='all' else 'Original task')
    for i,z in enumerate(v):l.text(i+1,z+y,f'{z:.1f}',ha='center',color=color)
l.set_xticks([1,2,3,4]);l.set_xlabel('Available directions');l.set_title('After each expansion',weight='bold')
l.legend(frameon=False,loc='upper right');l.set_ylim(0,102);l.set_ylabel('12-step relative error (%)')
q=b.pivot_table(index='case',columns='method',values='value').loc[['original','early','second','all']]
for i,(key,label,color) in enumerate([('scaled','Always use four','#8b9cb0'),('choose','Choose from experience','#08796c')]):
    bars=r.bar(np.arange(4)+.36*(i-.5),100*q[key],.35,color=color,label=label)
    r.bar_label(bars,fmt='%.1f',padding=3)
r.set_ylim(0,25);r.legend(frameon=False,loc='upper left',ncols=2,fontsize=9)
r.set_xticks(range(4),['Original','Two','Three','Four']);r.set_xlabel('Effects present in the test');r.set_title('Choosing how many directions to use',weight='bold')
for ax in (l,r):ax.spines[['top','right']].set_visible(False)
fig.supxlabel('Separate groups of 32 layouts. Both panels show forecast error in percent. Lower is better.',fontsize=10)
fig.savefig('expansion.png',dpi=155);fig.savefig('small.png',dpi=70)
