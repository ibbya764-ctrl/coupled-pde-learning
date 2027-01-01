import pandas as pd,numpy as np
s=pd.read_csv('static.csv');t=pd.read_csv('switch.csv')
assert len(s)==160 and len(t)==1536 and not s.isna().any().any() and np.isfinite(t).all().all()
assert not s.duplicated(['seed','case']).any() and not t.duplicated(['seed','block','i']).any()
print(s.groupby('case').mean().round(4).to_string())
print(t.groupby('block').mean().round(4).to_string())
print(t.mean().round(4))
print(t.query('block>0').groupby('i').mean().round(3).to_string())
print(((s.local_on>.5)&(s.used==1)).groupby(s.case).sum())
for path,n in [('preview',160),('strength',192)]:
    df=pd.read_csv(path+'.csv')
    assert len(df)==n and np.isfinite(df.drop(columns='case')).all().all() and not df.duplicated(['seed','case']).any()
    print(df.groupby('case').mean().round(4).to_string())
    for key,g in df.groupby('case'):
        d=(g.output-g.inside if path=='preview' else g.binary_smooth-g.smooth).values*100
        print(key,'gain pp, paired bootstrap interval, wins',d.mean(),np.percentile(np.random.default_rng(42).choice(d,(10000,len(d))).mean(1),[2.5,97.5]),(d>0).sum())
