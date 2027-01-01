from report import *
import matplotlib.pyplot as plt
fig,axes=plt.subplots(1,2,figsize=(9.8,4.75))
fig.subplots_adjust(left=.085,right=.975,top=.73,bottom=.24,wspace=.23)
fig.text(.038,.913,'Can a travelling wave help maintain its own medium?',size=16,weight='bold')
fig.text(.038,.825,'Mean relative error across 12 twisted fields. Site gains change after the eighth circuit.',size=11)
for m,label,c in [('frozen','Frozen field','#787786'),('live','Current activity','#047572'),('slow','Slow trace','#c3581e'),('random','Random probes','#4965b0')]:
    z,y,_=measurements(1,1,m)
    axes[0].plot(np.arange(1,33),z.mean(0),label=label,color=c,lw=1.8)
    axes[1].plot([0,8,16,32],y.mean(0),color=c,marker='o',lw=1.8,ms=4)
for ax,title in zip(axes,['Wave already in motion','New waves on frozen snapshots']):
    ax.grid(axis='y',alpha=.2);ax.spines[['top','right']].set_visible(False)
    ax.axvline(8,ls='--',lw=1,color='#555555')
    ax.set(xticks=[0,8,16,24,32],xlabel='Elapsed circuits',ylim=(0,None))
    ax.set_title(title,loc='left',size=11,weight='bold')
axes[0].set_ylabel('Relative error (%)')
fig.legend(*axes[0].get_legend_handles_labels(),loc='lower center',ncol=4,fontsize=9,frameon=False)
fig.savefig('ongoing_activity.png',dpi=180);fig.savefig('preview.png',dpi=82)
