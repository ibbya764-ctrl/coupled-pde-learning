import numpy as np,pandas as pd,matplotlib.pyplot as plt
for name,count in zip(['geometry','outside','stencil','online','blind','archive'],[608,640,160,1280,96,1280]):
    d=pd.read_csv(name+'.csv')
    assert len(d)==count and np.isfinite(d.select_dtypes('number')).all().all()
    keys=[k for k in ['seed','case','method','block','i'] if k in d]
    assert not d.duplicated(keys).any()
    print(name)
    if 'case' in d:
        print(d.pivot_table(index='case',columns='method',values='error').round(5))
        print(d.groupby('case').mean(numeric_only=True))
    elif 'method' in d:
        if name=='blind':
            b=d[d.method=='free']
            print(d.groupby([d.seed%2,'method']).mean().round(5).to_string())
        else: print(d.groupby('method').mean().round(5).to_string())
    else:
        print(d.groupby('block').mean().iloc[:,:6]);print(d[d.i==0].groupby('block').mean().iloc[:,:6]);print(d.mean().head(7))
print(d['size'].max())
diff=d.groupby('seed').mean().eval('original-selected').values*100
print('paired improvement pp',diff.mean(),np.percentile(np.random.default_rng(1).choice(diff,(10000,32)).mean(1),[2.5,97.5]))
fig,axes=plt.subplots(1,2,figsize=(7.6,4),layout='constrained')
for i,a in enumerate(axes):
    m=b[b.seed%2==i].mean(numeric_only=True).values[2:11].reshape(3,3)
    a.imshow(m,cmap='Blues',vmin=0,vmax=.29)
    for (j,k),v in np.ndenumerate(m):
        a.text(k,j,f'{v:.4f}',ha='center',va='center',color='white' if v>.17 else '#0c2544',fontsize=13)
    a.set_title(['Horizontal and vertical coupling','Diagonal coupling'][i])
    a.set_xticks([]);a.set_yticks([])
fig.suptitle('Weights learned from neighbouring field values',weight='bold',fontsize=15)
fig.supxlabel('Mean over 16 layouts per rule. Colour saturates at 0.29. Centre is the current site.',fontsize=10)
fig.savefig('learned_weights.png',dpi=155)
