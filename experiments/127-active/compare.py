import numpy as np,pandas as pd, matplotlib.pyplot as plt
z=pd.read_csv('dipole.csv')
p=z[z.budget==24].copy()
p['group']=p.case.clip(lower=3)
s=p.groupby(['method','group']).flag.mean()*100
d=p[p.group==5].pivot_table(index='seed',columns='method',values='flag')
print(np.percentile(np.random.default_rng(123).choice(100*(d.dipole-d['return']).values,(10000,32)).mean(1),[2.5,97.5]))
fig,ax=plt.subplots(figsize=(8,4.3),layout='constrained')
for j,(m,label,c) in enumerate([('return','Single-source probes','#748aa3'),('dipole','Opposite-sign probes available','#00796b')]):
    bars=ax.bar(np.arange(3)+.34*(j-.5),s[m],.33,color=c,label=label)
    ax.bar_label(bars,fmt='%.1f%%',padding=3)
ax.set_xticks(range(3),['Known cases\n(false alarms)','37–63% strength','75–90% strength'])
ax.set_ylim(0,119);ax.set_ylabel('Trials flagged (%)');ax.set_title('When did the model flag an unfamiliar link?',weight='bold')
ax.legend(loc='upper left',frameon=False,fontsize=9);ax.spines[['right','top']].set_visible(False)
fig.supxlabel('24 measurements per trial across 256 simulated layouts',fontsize=10)
fig.savefig('probe_results.png',dpi=155)
