import numpy as np,pandas as pd
r=np.random.default_rng(389)
def report(d):
    print((100*d.groupby(['block','method']).error.mean().unstack()).round(2).to_string())
def compare(d,a,b):
    s=d.groupby(['seed','method']).error.mean().unstack()
    z=(s[a]-s[b]).values*100
    print(a,'minus',b, np.round([z.mean(),*np.percentile(r.choice(z,(10000,len(z))).mean(1),[2.5,97.5])],3))
d=pd.read_csv('results.csv')
assert len(d)==24*(1040+32*7*7) and np.isfinite(d.error).all()
print(d[d.method=='expand'].groupby(['seed','block'])['count'].max().unstack().value_counts())
s=d[d.block<4]
for n in [1,8,280]:
    print('episodes',n)
    report(s[s.i<n])
    for h in [1,2,3]:compare(s[(s.block==h)&(s.i<n)],'single','expand')
print('stream')
print(s.groupby('method').error.mean()*100)
compare(s,'single','expand')
report(d[d.block>=4])
q=pd.read_csv('dictionary.csv')
assert len(q)==24*3*24*6 and np.isfinite(q.error).all()
report(q)
for h in range(3):compare(q[q.block==h],'ridge','free')
