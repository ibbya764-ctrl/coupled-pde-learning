import numpy as np,pandas as pd
for name in ['tangent','bounded']:
    d=pd.read_csv(name+'.csv')
    assert len(d)==384 and np.isfinite(d.error).all() and not d.duplicated(['seed','case','method']).any()
    print(name,d.pivot_table(index='case',columns='method',values='error'))
for name in ['concepts','rich']:
    d=pd.read_csv(name+'.csv')
    assert len(d)==832 and np.isfinite(d.select_dtypes('number')).all().all() and not d.duplicated(['seed','case','method','length']).any()
    print(name,d.groupby(['method','case','length']).mean().round(6).to_string())
    if name=='rich':
        for case in ['reflect','new']:
            v=d[(d['case']==case)&(d.length==2)].pivot(index='seed',columns='method',values='error')
            for method in ['train_pairs','rich_isolated']:
                diff=100*(v[method]-v.rich_pairs).values
                print(case,method,'minus rich pp',diff.mean(),np.percentile(np.random.default_rng(42).choice(diff,(10000,32)).mean(1),[2.5,97.5]))
c=pd.read_csv('cycles.csv')
assert len(c)==128 and not c.duplicated(['seed','training','length']).any() and np.isfinite(c.select_dtypes('number')).all().all()
print(c.groupby(['training','length']).mean())
