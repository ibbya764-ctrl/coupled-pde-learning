"""python report.py results16.csv.gz ..."""
import sys,pandas as pd,numpy as np
T=['usual','three','back','fast','new']
def ci(v):v=np.asarray(v,float);b=v[np.random.default_rng(331).integers(len(v),size=(5000,len(v)))].mean(1);return f'{v.mean():6.3f} [{np.percentile(b,2.5):.3f}, {np.percentile(b,97.5):.3f}] above 0 in {(v>0).sum()} of {len(v)}'
for file in sys.argv[1:]:
    d=pd.read_csv(file);V=lambda a,t,c='early':d[(d.arm==a)&(d.test==t)].groupby('seed')[c].mean().sort_index().to_numpy();A=list(d.arm.unique());print(f'\n===== {d.touches[0]} touches, {d.seed.nunique()} worlds =====')
    for c,n in(('early','moments 5 to 15'),('m31_45','moments 31 to 45')):print(f'\nerror, {n}');print(pd.DataFrame({t:[V(a,t,c).mean() for a in A] for t in T},index=A).round(3).to_string())
    for a in A:
        if a not in('trust','told'):print(f'\n{a} minus trust, moments 5 to 15');[print('  ',t.ljust(6),ci(V(a,t)-V('trust',t))) for t in T]
    print('\nshare of trust in the habit, moments 5 to 15');print(d[d.habit.notna()].groupby(['arm','test'],sort=False).habit.mean().unstack().round(2).to_string())
