import numpy as np,pandas as pd
s=pd.read_csv('baseline.csv')
print(s.groupby(['diffusion','averaged']).error.mean())
d=pd.read_csv('waves.csv')
print(d.groupby(['profile','band','method'])[['rate','forecast']].mean().round(4).to_string())
b=pd.read_csv('bridge.csv')
print(b.groupby(['diffusion','method'])[['error','matches']].mean())
for frame,keys,n in [(s,['seed','diffusion','averaged'],128),(d,['seed','profile','method','band'],1152),(b,['seed','diffusion','method'],128)]:
    assert len(frame)==n and not frame.duplicated(keys).any() and np.isfinite(frame.select_dtypes('number')).all().all()
def stat(x):
    z=x.to_numpy()*100
    print('mean difference pp',round(z.mean(),3),'paired 95% interval',np.percentile(np.random.default_rng(6).choice(z,(10000,len(z))).mean(1),[2.5,97.5]).round(3))
v=s.pivot(index='seed',columns=['diffusion','averaged'],values='error')
stat(v[0,0]-v[.16,0]);stat(v[0,1]-v[.16,0])
for k,t in d.groupby(['profile','band']):
    print(k)
    q=t.pivot(index='seed',columns='method',values='forecast')
    for name in ['isolated','average','scramble','weak']:
        print(name,'minus coupled');stat(q[name]-q.coupled)
for k,t in b.groupby('method'):
    print(k,'bridge');q=t.pivot(index='seed',columns='diffusion',values='error');stat(q[0]-q[.16])
q=pd.read_csv('selective.csv')
assert len(q)==576 and not q.duplicated(['seed','method','profile','band']).any() and np.isfinite(q[['rate','forecast']]).all().all()
print(q.groupby(['profile','band','method'])[['rate','forecast']].mean().round(5).to_string())
for k,t in q[q.band=='familiar'].groupby('profile'):
    v=t.pivot(index='seed',columns='method',values='forecast')
    print(k,'isolated minus selective');stat(v.isolated-v.selective)
