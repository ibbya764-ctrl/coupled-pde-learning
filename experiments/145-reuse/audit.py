import pandas as pd,numpy as np
for file,size,keys in [('reuse',960,['n']),('exchange',1536,['n','step']),('pairing',96,[]),('stress',896,['n','case'])]:
    d=pd.read_csv(file+'.csv')
    assert len(d)==size and np.isfinite(d.select_dtypes('number')).all().all() and not d.duplicated(['seed','method']+keys).any()
    print(file)
    print(d.groupby(keys+['method']).mean().iloc[:,:5].round(8).to_string())
    if file=='pairing':print('all correct',d.groupby('method').matches.min())
    if file=='stress':
        for method in ['recur','learned','fixed','local']:
            print(method)
            for g,a in d[d.method==method].groupby(['n','case']):
                x=100*a.error.to_numpy()
                print(g,'percent',x.mean(),np.percentile(np.random.default_rng(0).choice(x,(10000,len(x))).mean(1),[2.5,97.5]))
