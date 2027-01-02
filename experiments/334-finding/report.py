"""python report.py results.csv.gz"""
import sys,pandas as pd,numpy as np
T=['apart','alike','new','none'];d=pd.read_csv(sys.argv[1]);A=list(d.arm.unique())
def ci(v):v=np.asarray(v,float);b=v[np.random.default_rng(334).integers(len(v),size=(5000,len(v)))].mean(1);return f'{v.mean():6.3f} [{np.percentile(b,2.5):.3f}, {np.percentile(b,97.5):.3f}] above 0 in {(v>0).sum()} of {len(v)}'
V=lambda a,t,c='early':d[(d.arm==a)&(d.test==t)].groupby('seed')[c].mean().sort_index().to_numpy()
print(d.seed.nunique(),'worlds')
for c,n in(('early','error, moments 5 to 15'),('late','error, moments 16 to 45'),('side','share of places on the right side'),('chance','the same against a shape from another world')):
    x=pd.DataFrame({t:[V(a,t,c).mean() if len(V(a,t,c)) else np.nan for a in A] for t in T},index=A).dropna(how='all');print('\n'+n);print(x.round(3).to_string())
l=d[d.test=='life'];print('\nJust watching, share on the right side in the four quarters of life',l.groupby('number').side.mean().round(3).tolist(),', in the first ten moments after a switch',l.groupby('number').side_early.mean().round(3).tolist())
for c,n in(('early','moments 5 to 15'),('late','moments 16 to 45')):
    for ref in('guesses','sheet and guesses'):
        print(f'\neach minus "{ref}", {n}')
        for t in T:print(' ',t);[print('    ',a.ljust(20),ci(V(a,t,c)-V(ref,t,c))) for a in A if a!=ref and len(V(a,t,c))]
