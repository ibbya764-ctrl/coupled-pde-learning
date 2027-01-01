import numpy as np,pandas as pd,sympy as sp,csv
from volume import basis
s=pd.read_csv('degree.csv')
assert len(s)==96 and not s.duplicated(['seed','method']).any() and np.isfinite(s.select_dtypes('number')).all().all()
print(pd.crosstab([s.n,s.method],s.degree));print(s.groupby(['n','method']).mean().round(4).to_string())
d=pd.read_csv('transfer.csv')
assert len(d)==576 and not d.duplicated(['seed','method','case']).any() and np.isfinite(d.select_dtypes('number')).all().all()
g=d[d.case=='normal']
print(pd.crosstab([g.n,g.method],g.degree));print(pd.crosstab([g.n,g.method],g.pattern))
print(d.groupby(['n','case','method'])[['relative','orientation','volume','composition']].mean().round(6).to_string())
rows=[]
for seed,n,method,degree,*coef in csv.reader(open('coeff.csv')):
    n=int(n);degree=int(degree); coef=np.array(coef,float)
    if n==degree:
        idx,scale=basis(n*n,degree)
        A=sp.Matrix(n,n,sp.symbols('a:'+str(n*n)))
        assert len(coef)==len(idx)
        q=sum(int(np.rint(c))*sp.prod(A[int(j)] for j in ids) for c,ids in zip(coef,idx) if abs(c)>=.5)
        ok=sp.expand(q-A.det())==0
        if ok and int(seed)<2 and method=='practised':
            B=sp.Matrix(n,n,sp.symbols('b:'+str(n*n)))
            assert sp.expand(q.subs(dict(zip(A,B*A)),simultaneous=True)-q*B.det())==0
            print(n,q)
    else:ok=False
    rows.append([seed,n,method,ok])
scores=pd.DataFrame(rows,columns=['seed','n','method','exact'])
assert len(scores)==192
print(scores.groupby(['n','method']).exact.sum())
scores.to_csv('rounding.csv',index=False)
for n in [2,3]:
    v=g[g.n==n].pivot(index='seed',columns='method',values='relative')
    delta=100*(v.joint-v.practised).values
    print(n,'gain pp',delta.mean(),np.percentile(np.random.default_rng(3).choice(delta,(10000,len(delta))).mean(1),[2.5,97.5]))
