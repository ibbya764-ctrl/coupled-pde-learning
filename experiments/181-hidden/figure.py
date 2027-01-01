import csv,numpy as np,matplotlib.pyplot as plt
def stats(path,mode=None):
    rows=list(csv.DictReader(open(path+'.csv')))
    rows=[z for z in rows if mode is None or z['mode']==mode]
    t=sorted({int(z['n']) for z in rows})
    return np.array(t),np.array([[float(z['correct'])*100 for z in rows if int(z['n'])==n] for n in t]).mean(1)
fig,(a,b)=plt.subplots(1,2,figsize=(9,3.9),sharey=True)
x,y=stats('history')
a.plot(x[:7],y[:7],'-o',color='#006e65')
a.set_title('Learning the hidden links',weight='bold')
a.set_xlabel('Distinct examples per site')
a.set_ylabel('Correct source identified (%)')
a.set_xticks([1,2,3,4,5,6,8])
for mode,label,color in [('permanent','Keep all scores','#bd562b'),('fading','Discount old scores','#006e65')]:
    x,y=stats('stress',mode)
    b.plot(x-12,y,'-o',color=color,label=label)
b.set_title('After half the receivers switch',weight='bold')
b.set_xlabel('New examples per site')
b.set_xticks([0,2,4,6,8,10,12]);b.legend(frameon=False,loc='lower right')
for ax in [a,b]:
    ax.set_ylim(-3,105);ax.spines[['top','right']].set_visible(False)
    ax.grid(axis='y',alpha=.22)
fig.tight_layout()
fig.savefig('hidden_links.png',dpi=160);fig.savefig('small.png',dpi=80)
