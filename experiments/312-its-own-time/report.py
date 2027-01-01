import pandas as pd,numpy as np,sys
d=pd.read_csv(sys.argv[1]);d['net']=(d.prepared-d['false'])/7;ex=d.kind.str.startswith('exam');x=d[ex];l=d[~ex];A=list(d.arm.unique())
def ci(v):
    v=np.asarray(v,float);i=np.random.default_rng(312).integers(len(v),size=(5000,len(v)))
    return f'{v.mean():6.2f} [{np.percentile(v[i].mean(1),2.5):.2f}, {np.percentile(v[i].mean(1),97.5):.2f}] above 0 in {(v>0).sum()} of {len(v)}'
def u(r,a,**k):
    q=x[(x.room==r)&(x.arm==a)]
    for c,v in k.items():q=q[q[c]==v]
    return q.groupby('seed').net.mean().to_numpy()
print('Understanding of the six real things, (prepared - false)/7, mean over worlds. 1 is perfect.')
for r in d.room.unique():
    q=x[x.room==r];t=q.groupby(['arm','moment']).net.mean().unstack().reindex(A);t['whole life']=[u(r,a).mean() for a in A]
    z=q[q.moment==72];t['new@72']=z[z.kind=='exam_new'].groupby('arm').net.mean();t['old@72']=z[z.kind=='exam_old'].groupby('arm').net.mean()
    s=l[l.room==r].groupby('arm').kind.value_counts(normalize=True).unstack().fillna(0);t['time on noise']=s['noise']
    print('\nROOM',r);print(t.round(2).to_string())
print('\nWhole-life difference, paired by world, mean [95% interval]')
for r in d.room.unique():
    for a,b in [('opportunity',c) for c in('turns','random','stay_until_done','biggest_surprise','equal_pull','told')]+[(f'opportunity+{c}','opportunity') for c in('clock','mortal','rest')]:print(r.ljust(8),f'{a} minus {b}'.ljust(44),ci(u(r,a)-u(r,b)))
for r in d.room.unique():
    print(r,'moment 48, clock minus plain',ci(u(r,'opportunity+clock',moment=48)-u(r,'opportunity',moment=48)))
    print(r,'moment 24, opportunity minus turns',ci(u(r,'opportunity',moment=24)-u(r,'turns',moment=24)))
    n=l[(l.room==r)&(l.kind=='noise')].groupby(['arm','seed']).size().unstack().reindex(A).fillna(0)/72
    print(r,'time on noise, opportunity minus equal_pull',ci(n.loc['opportunity']-n.loc['equal_pull']))
