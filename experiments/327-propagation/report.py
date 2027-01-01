import pandas as pd,numpy as np,sys
d=pd.read_csv(sys.argv[1]);A=list(d.arm.unique())
def ci(v):
    v=np.asarray(v,float);i=np.random.default_rng(327).integers(len(v),size=(5000,len(v)));return f'{v.mean():6.3f} [{np.percentile(v[i].mean(1),2.5):.3f}, {np.percentile(v[i].mean(1),97.5):.3f}] above 0 in {(v>0).sum()} of {len(v)}'
def V(a,h,s=3,lo=1,hi=10):return d[(d.arm==a)&(d.history==h)&(d.season==s)&d.k.between(lo,hi)].groupby('seed').e.mean().sort_index().to_numpy()
c=d[d.season==3].assign(stage=lambda x:pd.cut(x.k,[0,1,5,10,20,40],labels=['1','2-5','6-10','11-20','21-40']));print('Error on C after 32 touches');print(c.groupby(['arm','history','stage'],observed=True,sort=False).e.mean().unstack().round(3).to_string())
print('\nWhole seasons');print(d.groupby(['arm','history','season'],sort=False).e.mean().unstack().round(3).to_string())
print('\nPaired by world, mean [95% interval]. First ten problems of C unless said\n\n1. Gain from having met A: never met A (O, B, C) minus met A (A, B, C)')
for a in A:print('  ',a.ljust(15),ci(V(a,'OBCA')-V(a,'ABCA')))
print('\n   the same, first problem only')
for a in A:print('  ',a.ljust(15),ci(V(a,'OBCA',hi=1)-V(a,'ABCA',hi=1)))
print('\n2. After A, B: one law minus each')
for a in A[1:]:print('  ',a.ljust(15),ci(V('law','ABCA')-V(a,'ABCA')))
print('\n3. After A, B: each minus told')
for a in A[2:]:print('  ',a.ljust(15),ci(V(a,'ABCA')-V('told','ABCA')))
print('\n4. After A, B: pairs')
for a,b in(('near','ring'),('far','ring'),('near','settle'),('far','settle'),('ring_unweighed','ring'),('settle','settle_look'),('ring','settle')):print('  ',(a+' minus '+b).ljust(30),ci(V(a,'ABCA')-V(b,'ABCA')))
print('\n5. A, B, C, A. Share of problems in C that used a lesson which until then had learned mostly from A, and number of lessons at the end of life')
for a in A[2:]:
    x=d[(d.arm==a)&(d.history=='ABCA')];o=[]
    for s,g in x.groupby('seed'):
        b=g[g.season<3];m=b.groupby('used')['style'].agg(lambda q:(q=='A').mean());u=g[g.season==3];o.append([(u.used.map(m).fillna(-1)>.5)[u.k.between(l,h).values].mean() for l,h in((1,1),(2,5),(6,10),(11,40))]+[(u.used.map(m).isna())[u.k.values<=10].mean(),g.lessons.max()])
    print('  ',a.ljust(15),'problem 1, 2-5, 6-10, 11-40:',np.round(np.mean(o,0)[:4],2),' newly opened in first ten:',round(np.mean(o,0)[4],2),' lessons:',round(np.mean(o,0)[5],1))
