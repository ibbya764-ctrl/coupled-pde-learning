"""python report.py results.csv.gz"""
import sys,pandas as pd,numpy as np
d=pd.read_csv(sys.argv[1]);n=d.seed.nunique();print(n,'worlds')
def ci(v):v=np.asarray(v,float);b=v[np.random.default_rng(335).integers(len(v),size=(5000,len(v)))].mean(1);return f'{v.mean():6.3f} [{np.percentile(b,2.5):.3f}, {np.percentile(b,97.5):.3f}] above 0 in {(v>0).sum()} of {len(v)}'
w=d[d.arm=='words'];print('\nwords: share of stretches whose word belongs to that kind, kinds (of six) with a word of their own');print(w.groupby('way')[['pure','own']].mean().round(2).to_string())
l=d[d.way=='links'];print('\nlinks: share that join the same kind (chance 0.17), and worlds where it is under 0.3');print(l.groupby('arm',sort=False).right.agg(['mean',lambda x:(x<.3).sum()]).round(3).to_string(header=False))
c=l[l.cost.notna()].pivot(index='seed',columns='arm',values='cost');print('misfit: nothing shared',c['nothing shared'].mean().round(3),', unrelated lives',c['unrelated lives'].mean().round(3),', lower for lives in the same world in',(c['nothing shared']<c['unrelated lives']).sum(),'of',n)
for way in('wind to sound','sound to wind'):
    x=d[d.way==way];A=list(x.arm.unique());V=lambda a,c:x[x.arm==a].sort_values('seed')[c].to_numpy();print('\n=====',way,'=====');print(x.groupby('arm',sort=False)[['expects','next','early','late']].mean().round(3).to_string())
    print('expecting the right kind before it begins, each minus no order');[print('  ',a.ljust(26),ci(V(a,'expects')-V('no order','expects'))) for a in A if a not in('no order','listening')]
    print('same, each minus links shuffled');[print('  ',a.ljust(26),ci(V(a,'expects')-V('links shuffled','expects'))) for a in('shared moments','nothing shared','unrelated lives')]
    print('error of the next change, steps 2 to 4, no order minus each');[print('  ',a.ljust(26),ci(V('no order','next')-V(a,'next'))) for a in A if a not in('no order','listening')]
    for c,nm in(('early','steps 2 to 4'),('late','steps 5 to 10')):print('no order minus each,',nm);[print('  ',a.ljust(26),ci(V('no order',c)-V(a,c))) for a in A if a!='no order']
