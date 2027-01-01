from audit import *
import matplotlib.pyplot as plt
s=read('repair');choices=read('choices')
assert len(choices)==48
fig,axs=plt.subplots(1,2,figsize=(10,4.1),sharey=True)
for case,ax in zip(['scatter','block'],axs):
    for i,(key,name,color) in enumerate([('empty','No repair','#99abba'),('equal','Force agreement','#c76837'),('aligned','Preserve local differences','#087e75'),('complete','Fully observed','#273c59')]):
        v=[]
        for k in ['flat','curved','rough']:
            z=[float(r['error'])*100 for r in s if r['case']==case and r['method']==key and r['kind']==k]
            v.append(np.mean(z))
        ax.bar(np.arange(3)+.19*(i-1.5),v,width=.175,color=color,label=name)
    ax.set_xticks(range(3),['Flat','Smooth curve','Irregular'])
    ax.set_title('Scattered gaps' if case=='scatter' else 'One missing patch',weight='bold')
    ax.spines[['top','right']].set_visible(False);ax.set_axisbelow(True);ax.grid(axis='y',alpha=.2)
axs[0].set_ylabel('Wave forecast error (%)')
fig.legend(*axs[0].get_legend_handles_labels(),loc='lower center',ncol=4,frameon=False,fontsize=9)
fig.tight_layout(rect=(0,.10,1,1));fig.savefig('route_repair.png',dpi=160);fig.savefig('small.png',dpi=80)
for kind in ['flat','curved','rough']:
    subset=[z for z in choices if z['kind']==kind]
    print(kind,'chose aligned',sum(z['chosen']=='aligned' for z in subset),'hidden change',np.mean([float(z['hidden_difference']) for z in subset]))
    keys={(z['seed'],z['chosen']) for z in subset}
    print('selected test wave error',100*np.mean([float(z['error']) for z in s if z['kind']==kind and z['case']=='scatter' and (z['seed'],z['method']) in keys]))
