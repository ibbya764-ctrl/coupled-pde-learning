import pandas as pd, numpy as np
d=pd.read_csv('stream.csv')
assert len(d)==83200 and np.isfinite(d.select_dtypes('number')).all().all() and not d.duplicated(['seed','method','block','i']).any()
for desc,s in [('first',d.query('i==0')),('first eight',d.query('i<8')),('last twenty',d[((d.block==0)&(d.i>=260))|((d.block>0)&(d.i>=60))]),('whole stream',d)]:
    print(desc,s.pivot_table(index='method',columns='block',values='error').round(4),s.groupby('method').error.mean())
    v=s.pivot_table(index='seed',columns='method',values='error')
    for key in ['forget','isolated','uniform','leaky']:
        a=100*(v[key]-v.full).values
        print(key,'minus full',a.mean(),np.percentile(np.random.default_rng(1).choice(a,(10000,32)).mean(1),[2.5,97.5]))
print(d[d.method=='full'].groupby('block').recall.mean())
q=pd.read_csv('scale.csv')
assert len(q)==192 and np.isfinite(q.error).all() and not q.duplicated(['seed','band','scale','method']).any()
print(q.pivot_table(index=['scale','method'],columns='band',values='error').round(4))
u=pd.read_csv('choose.csv')
assert len(u)==256 and np.isfinite(u.error).all() and not u.duplicated(['seed','band','method']).any()
print(u.pivot_table(index='band',columns='method',values='error').round(4))
print(u.groupby('band').avg_scale.mean())
for band,t in u.groupby('band'):
    v=t.pivot(index='seed',columns='method',values='error')
    a=100*(v[1]-v[4]).values
    print(band,'native minus selected',a.mean(),np.percentile(np.random.default_rng(2).choice(a,(10000,16)).mean(1),[2.5,97.5]))
