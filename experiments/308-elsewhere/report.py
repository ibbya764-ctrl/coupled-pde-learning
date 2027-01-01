import pandas as pd,numpy as np,sys
d=pd.read_csv(sys.argv[1]);d['net']=d.prepared-d['false'];A=list(d.arm.unique());J=['same','moved','turned','mirrored','unrelated','naive']
def ci(x):
    x=np.asarray(x,float);i=np.random.default_rng(308).integers(len(x),size=(5000,len(x)))
    return f'{x.mean():6.2f} [{np.percentile(x[i].mean(1),2.5):.2f}, {np.percentile(x[i].mean(1),97.5):.2f}], above 0 in {(x>0).sum()} of {len(x)}'
def g(r,a,j,m='net',k=0):return d[(d.rest==r)&(d.arm==a)&(d.journey==j)&(d['pass']==k)].sort_values('seed')[m].to_numpy()
for r in d.rest.unique():
    print(f'\nREST {r}. First meeting, prepared/false out of 16 sites');print(' '*18,*[x.rjust(12) for x in J])
    for a in A:print(a.ljust(18),*[f"{g(r,a,j,'prepared').mean():.1f}/{g(r,a,j,'false').mean():.1f}".rjust(12) for j in J])
    print('Fourth meeting')
    for a in A:print(a.ljust(18),*[f"{g(r,a,j,'prepared',3).mean():.1f}/{g(r,a,j,'false',3).mean():.1f}".rjust(12) for j in J])
T=d.rest.max();print('\nNet on the first meeting, paired by world, mean [95% interval]')
for n,x in [(f'spread, moved minus {b}',g(T,'spread','moved')-g(T,'spread',b)) for b in('naive','mirrored','unrelated')]+[('spread, turned minus mirrored',g(T,'spread','turned')-g(T,'spread','mirrored'))]+[
  ('spread, moved, long rest minus none',g(T,'spread','moved')-g(0,'spread','moved'))]+[(f'moved, spread minus {a}',g(T,'spread','moved')-g(T,a,'moved')) for a in A if a!='spread']+[
  ('turned, spread minus spread_compass',g(T,'spread','turned')-g(T,'spread_compass','turned')),('spread, unrelated minus naive',g(T,'spread','unrelated')-g(T,'spread','naive')),
  ('spread, moved, false on fourth minus first',g(T,'spread','moved','false',3)-g(T,'spread','moved','false'))]:print(n.ljust(44),ci(x))
