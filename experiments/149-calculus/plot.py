import pandas as pd,numpy as np,matplotlib.pyplot as plt
fig,axes=plt.subplots(1,2,figsize=(10,4.5),layout='constrained')
for ax,name,title,methods in zip(axes,['waves','selective'],['During learning','After learning, fresh trials'],[['isolated','coupled'],['isolated','uniform','selective']]):
    df=pd.read_csv(name+'.csv');q=df[df.band=='familiar'].pivot_table(index='profile',columns='method',values='forecast')*100
    for k,m in enumerate(methods):
        x=np.arange(3)+.26*(k-.5*(len(methods)-1))
        bars=ax.bar(x,q.loc[['flat','smooth','step'],m],.25,label=['Isolated','Uniform','Selective'][k],color=['#677b99','#bb5426','#007064'][k])
        ax.bar_label(bars,fmt='%.1f',fontsize=9,padding=2)
    ax.set_xticks(range(3),['Constant','Smooth','Step']);ax.set_title(title,weight='bold');ax.legend(ncols=len(methods),loc='upper left',frameon=False,fontsize=9)
    ax.set_ylim(0,123);ax.spines[['right','top']].set_visible(False)
axes[0].set_ylabel('Relative forecast error (%)')
fig.supxlabel('Wave speed profile  ·  training wavelengths  ·  32 trials per panel')
fig.savefig('sharing.png',dpi=160);fig.savefig('small.png',dpi=70)
