import pandas as pd,numpy as np
for name,count in [('dynamics',160),('direct',192)]:
    d=pd.read_csv(name+'.csv')
    assert len(d)==count and np.isfinite(d.select_dtypes('number')).all().all() and not d.duplicated(['seed','method']).any()
    print(d.groupby('method')[['error','child','parent']].mean().round(5))
    print(d.groupby([d.seed%2,'method']).mean().iloc[:,4:13].round(4).to_string())
def paired(df,a,b):
    t=(df[a]-df[b]).values*100
    print(a,'minus',b,'pp',t.mean(),np.percentile(np.random.default_rng(65).choice(t,(10000,len(t))).mean(1),[2.5,97.5]))
for name,a,b in [('dynamics','solve','inertia'),('direct','isolated','pass12'),('direct','relax','annealed')]:
    paired(pd.read_csv(name+'.csv').pivot(index='seed',columns='method',values='error'),a,b)
s=pd.read_csv('recall.csv')
assert len(s)==1024 and np.isfinite(s).all().all() and not s.duplicated(['seed','block','i']).any()
print(s.mean());print(s[s.i==0].groupby('block').mean().to_string())
print(s.query('i==0 and block==3').choice.value_counts())
for a,b in [('recent','archive'),('archive','packed')]:paired(s.groupby('seed').mean(),a,b)
d=pd.read_csv('combine.csv')
assert len(d)==480 and np.isfinite(d[['error','mae']]).all().all() and not d.duplicated(['seed','case','method']).any()
print(d.pivot_table(index='case',columns='method',values='error'))
print(d.pivot_table(index='case',columns='method',values='mae'))
for k,g in d.groupby('case'):
    print(k);paired(g.pivot(index='seed',columns='method',values='error'),'global_rule','guard')
