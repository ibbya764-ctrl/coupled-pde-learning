"""python report.py results32.csv.gz ..."""
import sys,pandas as pd,numpy as np
T=['apart','alike','new']
def ci(v):v=np.asarray(v,float);b=v[np.random.default_rng(332).integers(len(v),size=(5000,len(v)))].mean(1);return f'{v.mean():6.3f} [{np.percentile(b,2.5):.3f}, {np.percentile(b,97.5):.3f}] above 0 in {(v>0).sum()} of {len(v)}'
for file in sys.argv[1:]:
    d=pd.read_csv(file);V=lambda a,t,c='early':d[(d.arm==a)&(d.test==t)].groupby('seed')[c].mean().sort_index().to_numpy();A=list(d.arm.unique());print(f'\n===== {d.touches[0]} touches, {d.seed.nunique()} worlds =====')
    for c,n in(('early','moments 5 to 15'),('late','moments 16 to 45')):print(f'\nerror, {n}');print(pd.DataFrame({t:[V(a,t,c).mean() for a in A] for t in T},index=A).round(3).to_string())
    for c,n in(('early','moments 5 to 15'),('late','moments 16 to 45')):
        print(f'\neach minus sheet, {n}')
        for t in T:
            print(' ',t);[print('    ',a.ljust(24),ci(V(a,t,c)-V('sheet',t,c))) for a in A if a!='sheet']
    print('\nJust watching. Split into two by their laws alone, share of places on the right side, minus the same for a shape from another world');[print('  ',t.ljust(6),round(V('sheet',t,'as_one').mean(),2),'against',round(V('sheet',t,'as_one_chance').mean(),2),ci(V('sheet',t,'as_one')-V('sheet',t,'as_one_chance'))) for t in T]
    print('trust in the narrow view, at the border minus inside');[print('  ',t.ljust(6),round(V('sheet',t,'narrow_inside').mean(),2),ci(V('sheet',t,'narrow_edge')-V('sheet',t,'narrow_inside'))) for t in T]
