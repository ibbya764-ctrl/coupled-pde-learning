import numpy as np,pandas as pd
for path,count,keys in [('inverse',288,['seed','train','case']),('laws',8448,['seed','train','regime','i','j']),('repair',1152,['seed','method','budget','case']),('confirm',1536,['seed','method','budget','case'])]:
    d=pd.read_csv(path+'.csv')
    assert len(d)==count and np.isfinite(d.select_dtypes('number')).all().all() and not d.duplicated(keys).any()
    print(path)
    if path=='inverse':print(d.groupby(['train','case']).mean().round(5).to_string())
    elif path=='laws':
        d['accept']=d.internal<.05
        print(d.groupby(['regime','train','holds']).mean().round(5).to_string())
        print(d.groupby(['regime','train','seed'])[['holds','accept']].sum().groupby(level=[0,1]).mean())
        for tol in [.01,.02,.05,.08,.1]:
            print('threshold',tol,((d.internal<tol)==d.holds).groupby([d.regime,d.train]).mean().to_dict())
    else:
        print(d.pivot_table(index=['method','case'],columns='budget',values='success').round(4))
        print(d[d.budget==16].groupby(['method','case'])[['error','false_accept']].mean().round(5))
        t=d[(d.case=='mirror')&(d.budget==16)].pivot(index='seed',columns='method',values='success')
        for method in t.columns:
            if method=='coverage':continue
            diff=(t.coverage-t[method]).values*100
            print('coverage vs',method,'pp',diff.mean(),np.percentile(np.random.default_rng(123).choice(diff,(10000,32)).mean(1),[2.5,97.5]))
