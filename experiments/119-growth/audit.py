import numpy as np,pandas as pd, matplotlib.pyplot as plt
for name,n,keys in [('expand',640,['method']),('relations',2304,['method','anchors']),('transport',960,['neighbours']),('select_map',160,[])]:
    df=pd.read_csv(name+'.csv')
    assert len(df)==n and not df.duplicated(['seed','case']+keys).any() and np.isfinite(df.select_dtypes('number')).all().all()
    print(name,df.groupby(['case']+keys).mean().round(5).to_string())
def gain(vec):
    print(round(vec.mean(),2),np.percentile(np.random.default_rng(12).choice(vec,(10000,32)).mean(1),[2.5,97.5]).round(2))
s=pd.read_csv('expand.csv')
p=s[s.method!='gate'].pivot(index=['case','seed'],columns='method',values='value')*100
for name,t in p.groupby(level=0):
    print(name,'one - expanded pp');gain((t.one-t.expanded).values)
for name,t in df.groupby('case'):
    print(name,'selected - straight pp');gain(100*(t.selected-t.straight).values)
print(pd.crosstab(df.case,df.choice))
fig,ax=plt.subplots(1,2,figsize=(11,4.5),layout='constrained')
for i,(t,names,labels,title) in enumerate([(p.groupby(level=0).mean().loc[['smooth','split','patch','return']],['one','expanded'],['Smooth','Split','Patchy','Original'],'Wave forecast error  ·  lower is better'),(df.groupby('case').mean().loc[['clean','warped','strong','noise']]*100,['straight','selected'],['Clean','Warped','Strong warp','Noisy'],'Exact transfer  ·  higher is better')]):
    a=ax[i];x=np.arange(4)
    for j,key in enumerate(names):
        bars=a.bar(x+.35*(j-.5),t[key],.34,color=['#7b8da5','#00796e'][j],label=[['One direction','Expanded'],['Straight distances','Automatic choice']][i][j])
        a.bar_label(bars,fmt='%.1f',padding=3,fontsize=9)
    a.set_xticks(x,labels);a.set_ylim(0,[78,125][i]);a.set_yticks(np.arange(0,[71,101][i],20),[str(k)+'%' for k in np.arange(0,[71,101][i],20)])
    a.legend(ncols=2,loc='upper center',frameon=False,fontsize=9);a.spines[['right','top']].set_visible(False)
    a.set_title(title,pad=10,fontsize=12,weight='bold')
fig.supxlabel('Separate experiments, each averaged over 32 random seeds',fontsize=10)
fig.savefig('geometry_tests.png',dpi=160);fig.savefig('small.png',dpi=70)
