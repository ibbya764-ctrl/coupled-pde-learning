import numpy as np,csv,matplotlib.pyplot as plt
c=list(csv.DictReader(open('robust.csv')))
fig,axes=plt.subplots(1,2,figsize=(10,4.5),sharey=True)
colors=['#007a72','#c5671a','#5b539f']
for ax,key,title in zip(axes,['count','error'],['Replay updates per site','Wave forecast error (%)']):
    for i,(mode,label) in enumerate(zip(['ordered','adaptive','defer'],['Full replay in order','Largest error first','Defer extreme errors'])):
        for j,cond in enumerate(['clean','bad']):
            z=np.array([float(r[key]) for r in c if r['method']==mode and r['condition']==cond])*(100 if key=='error' else 1)
            y=i*1.35+j*.42
            ax.barh(y,z.mean(),.32,color=colors[i],alpha=1 if j==0 else .5)
            ax.text(z.mean()+.35,y,f'{z.mean():.2f}',va='center',fontsize=9)
    ax.set_title(title,weight='bold',fontsize=12);ax.set_yticks(np.arange(3)*1.35+.21,['Full replay in order','Largest error first','Defer extreme errors'])
    ax.set_xlim(0,29 if key=='count' else 17)
    ax.spines[['left','right','top']].set_visible(False)
    ax.tick_params(axis='y',length=0)
axes[0].invert_yaxis()
fig.text(.53,.04,'Darker bars show clean training data. Lighter bars show one incorrect observation per site.',ha='center',fontsize=10)
fig.tight_layout(rect=[0,.08,1,1]);fig.savefig('replay_policy.png',dpi=165);fig.savefig('small.png',dpi=75)
