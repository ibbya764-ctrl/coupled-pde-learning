import matplotlib.pyplot as plt,numpy as np,pandas as pd
fig,(l,r)=plt.subplots(1,2,figsize=(10.6,4.5),layout='constrained')
a=pd.read_csv('ring.csv');a=a[a.case.isin(['cut','closed'])].copy();a['accuracy']=a.closed==(a.case=='closed')
for name,c,label in [('adaptive','#007969','Reassess after each probe'),('near','#ce6227','Probe near gaps'),('random','#61738a','Random')]:
    s=a[a.method==name].groupby('budget').accuracy.mean()*100
    l.plot(s.index,s,'o-',color=c,label=label,lw=2.5)
l.set_xticks(s.index);l.set_ylim(45,104);l.set_title('Intact ring or a single cut?',weight='bold')
l.set_xlabel('Number of probes');l.set_ylabel('Correct classifications (%)');l.legend(frameon=False,loc='center right',bbox_to_anchor=(1,.37))
x=np.arange(3)
for j,(path,method,label,color) in enumerate([('wave','adaptive','Fixed list, adaptive','#8293a7'),('continuous','random','Continuous, random','#cd662b'),('continuous','adaptive','Continuous, adaptive','#007969')]):
    d=pd.read_csv(path+'.csv');s=d[(d.method==method)&(d.budget==4)].groupby('case').error.mean()
    bars=r.bar(x+.27*(j-1),100*s[['grid','between','outside']],.26,color=color,label=label)
    r.bar_label(bars,fmt='%.1f',padding=2,fontsize=9)
r.set_xticks(x,['On list','Between entries','Beyond range']);r.set_ylim(0,95);r.set_ylabel('Relative forecast error (%)')
r.set_title('Wave forecasts after four measurements',weight='bold');r.legend(frameon=False,loc='upper left')
for ax in (l,r):ax.spines[['right','top']].set_visible(False)
fig.savefig('active_tests.png',dpi=155);fig.savefig('small.png',dpi=70)
