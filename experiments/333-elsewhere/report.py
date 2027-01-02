"""python report.py results.csv.gz"""
import sys,pandas as pd,numpy as np
T=['same','another','none']
def ci(v):v=np.asarray(v,float);b=v[np.random.default_rng(333).integers(len(v),size=(5000,len(v)))].mean(1);return f'{v.mean():6.3f} [{np.percentile(b,2.5):.3f}, {np.percentile(b,97.5):.3f}] above 0 in {(v>0).sum()} of {len(v)}'
D=pd.read_csv(sys.argv[1]);print(D.seed.nunique(),'worlds')
for way in D.way.unique():
    d=D[D.way==way];A=list(d.arm.unique());V=lambda a,t,c='early':d[(d.arm==a)&(d.test==t)].groupby('seed')[c].mean().sort_index().to_numpy();print('\n=====',way,'=====')
    for c,n in(('early','steps 3 to 7'),('late','steps 8 to 14'),('sure4','how sure of a relation after 4 steps'),('sure14','how sure after 14')):print('\n'+('error, ' if c in('early','late') else '')+n);print(pd.DataFrame({t:[V(a,t,c).mean() for a in A if 'sure' not in c or ('+' not in a and a!='alone')] for t in T},index=[a for a in A if 'sure' not in c or ('+' not in a and a!='alone')]).round(3).to_string())
    print('\neach minus "other sense", steps 3 to 7 (+ trust: against "other sense + trust")')
    for t in T:
        print(' ',t);[print('    ',a.ljust(38),ci(V(a,t)-V('other sense'+(' + trust' if '+' in a or a=='alone' else ''),t))) for a in A if a not in('other sense','other sense + trust')]
