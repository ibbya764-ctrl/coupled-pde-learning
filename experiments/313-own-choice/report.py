import pandas as pd,numpy as np,sys
d=pd.read_csv(sys.argv[1]);d['net']=(d.prepared-d['false'])/7;ex=d.kind.str.startswith('exam');x=d[ex];l=d[~ex];A=list(d.arm.unique())
def ci(v):
    v=np.asarray(v,float);i=np.random.default_rng(313).integers(len(v),size=(5000,len(v)))
    return f'{v.mean():6.2f} [{np.percentile(v[i].mean(1),2.5):.2f}, {np.percentile(v[i].mean(1),97.5):.2f}] above 0 in {(v>0).sum()} of {len(v)}'
def u(r,a):q=x[(x.room==r)&(x.arm==a)];return q.groupby('seed').net.mean().to_numpy()
print('Understanding of the six real things, (prepared - false)/7, mean over worlds. 1 is perfect. Then shares of life.')
for r in d.room.unique():
    q=x[x.room==r];t=q.groupby(['arm','moment']).net.mean().unstack().reindex(A);t['whole life']=[u(r,a).mean() for a in A]
    s=l[l.room==r].groupby('arm').kind.value_counts(normalize=True).unstack().fillna(0)
    for c in('new','old','noise','lost'):t[c]=s[c] if c in s else 0.
    print('\nROOM',r);print(t.round(2).to_string())
print('\nWhole-life difference, paired by world, mean [95% interval]')
for r in d.room.unique():
    for a,c in [('weighs',k) for k in A if k!='weighs']+[('weighs_or_waits',k) for k in('outside_rule','fixed_price_0.20')]+[('one_law','random'),('one_law','turns')]:print(r.ljust(8),f'{a} minus {c}'.ljust(34),ci(u(r,a)-u(r,c)))
