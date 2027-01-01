from report import *
import matplotlib.pyplot as plt
s=read('ablation')
fig,ax=plt.subplots(figsize=(8.6,4.5))
fig.subplots_adjust(left=.1,right=.96,bottom=.17,top=.75)
fig.text(.06,.91,'When a noisy wave becomes predictable',fontsize=17,weight='bold')
fig.text(.06,.81,'Mean error on clean future signals across 16 simulations. Lower is better.',fontsize=11)
times=[0,1,2,4,8,16,32,64,96]
for m,name,c in [('frozen','Frozen metric','#9c5a34'),('ungated','Unfiltered predictor','#4a6486'),('adaptive','Adaptive metric','#00796f')]:
 a=np.array([get(s,m,n)[:,0] for n in times])
 ax.plot(np.arange(9),a.mean(1),label=name,color=c,lw=2.5,marker='o',ms=4)
ax.set(xticks=np.arange(9),xticklabels=times,yticks=[0,20,40,60,80],yticklabels=['0%','20%','40%','60%','80%'],xlabel='Updates per site (doubling intervals after the first update)',ylim=(0,85))
ax.spines[:].set_visible(False);ax.tick_params(length=0,pad=6);ax.grid(axis='y',alpha=.15)
ax.legend(frameon=False,fontsize=10,loc='center right')
fig.savefig('metric_adaptation.png',dpi=165)
fig.savefig('small.png',dpi=75)
