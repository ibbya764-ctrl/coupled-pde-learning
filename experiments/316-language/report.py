import pandas as pd,numpy as np,sys
d=pd.read_csv(sys.argv[1]);A=['given','private','pairs_only','no_shared_event','waves_10','waves_30','waves_100','waves_300','waves_1000'];x=d[d.arm.isin(A)]
def ci(v):
    v=np.asarray(v,float);i=np.random.default_rng(316).integers(len(v),size=(5000,len(v)))
    return f'{v.mean():6.2f} [{np.percentile(v[i].mean(1),2.5):.2f}, {np.percentile(v[i].mean(1),97.5):.2f}] above 0 in {(v>0).sum()} of {len(v)}'
t=x.groupby(['arm','what']).score.mean().unstack()[['known','relative','mirrored']];t[['pairs right','neighbours agree']]=x.groupby('arm')[['pairs','agree']].mean();print('Scores are (prepared - false)/7.');print(t.reindex(A).round(2).to_string())
u=x.groupby(['what','arm','seed']).score.mean();print('\nPaired by world, mean [95% interval]')
for a,b in(('waves_1000','private'),('waves_1000','pairs_only'),('waves_1000','no_shared_event'),('waves_1000','waves_30'),('waves_1000','given')):print(f'new relative: {a} minus {b}'.ljust(48),ci(u['relative'][a]-u['relative'][b]))
r=x[x.arm.isin(['waves_300','waves_1000'])&(x.what!='known')].copy();r['where']=np.select([r.own_dialect==1,r.own_dialect==0],['same dialect as most practice','other dialect'],'across a border')
print('\nNew journeys after 300 or 1000 waves, by dialect of the place');print(r.groupby(['what','where']).score.agg(['mean','size']).round(2).to_string())
e=d[d.what=='agreement'];print('\nNeighbours that agree, by sheet. A twist leaves at least one border of 16 links, so at most 0.969');print(e.groupby(['arm','waves']).agree.agg(['mean','max',lambda v:(v==1).mean()]).round(3).rename(columns={'<lambda_0>':'share of worlds fully agreed'}).to_string())
