from stats import *
import matplotlib.pyplot as plt
def subset(file,key,n):
 r=[a for a in file if a['mode']==key and int(a.get('n',a.get('count')))==n]
 assert len(r)==16
 return np.array([[float(x['state']),float(x['wave'])] for x in r])*100
D=read('transfer');B=read('delay');H=read('stress/delay');S=read('samples')
for key in ['scratch','prior']:
 for n in [0,1,2,4]:
    print(key,n,subset(S,key,n).mean(0))
print('adaptive transfer with no new-wave examples minus scratch with four')
compare(subset(S,'prior',0),subset(S,'scratch',4))
fig,axs=plt.subplots(1,2,figsize=(9,4.5),sharey=True)
fig.subplots_adjust(top=.72,left=.09,right=.96,bottom=.22,wspace=.14)
fig.text(.05,.9,'Can a rule learned from motion predict waves?',size=17,weight='bold')
fig.text(.05,.81,'Prediction error on new shears and stretches, averaged over 16 worlds per layout',size=11)
for ax,title,records in zip(axs,['Two wide bands','Sixteen small patches'],[B,H]):
 for key,label,color in [('local','Independent sites','#927246'),('field','Fixed diffusion','#597bb4'),('paired_adaptive','Adaptive diffusion','#007467')]:
    y=np.array([get(D,key,0,n)[:,0] if key!='paired_adaptive' and records is B else subset(records,key,n)[:,0] for n in [2,4,8,16]])
    ax.plot(np.arange(4),y.mean(1),label=label,lw=2.5,marker='o',color=color)
 ax.set_title(title,fontsize=11)
 ax.spines[:].set_visible(False);ax.grid(axis='y',alpha=.18);ax.tick_params(length=0,pad=6)
 ax.set(xticks=range(4),xticklabels=[2,4,8,16],ylim=(0,100),xlabel='Paired examples per site')
axs[0].set_ylabel('Relative state error (%)')
fig.legend(*axs[0].get_legend_handles_labels(),ncol=3,loc='lower center',frameon=False)
fig.savefig('motion_to_waves.png',dpi=175)
fig.savefig('preview.png',dpi=78)
