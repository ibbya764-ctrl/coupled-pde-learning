import pandas as pd,numpy as np
from itertools import combinations_with_replacement
import sympy as sp
r=np.random.default_rng(162)
for name,count,keys in [('discover',160,['method']),('probes',96,['method']),('relations',32,[]),('refined',160,['method'])]:
    t=pd.read_csv(name+'.csv')
    assert len(t)==count and np.isfinite(t.select_dtypes('number')).all().all() and not t.duplicated(['seed']+keys).any()
    print(name,t.groupby(keys).mean().round(6).to_string() if keys else t.mean())
    if name=='relations':assert (t.pick==3).all() and (t.degree==2).all()
v=t.pivot(index='seed',columns='method',values='error')
for m in ['initial','imagined','measured']:
    z=100*(v[m]-v.repaired)
    print(m,'minus repaired pp',z.mean(),np.percentile(r.choice(z,(10000,32)).mean(1),[2.5,97.5]))
labels='aa bb cc dd ab ac ad bc bd cd'.split()
pairs=[('abcd'.index(x),'abcd'.index(y)) for x,y in labels]
A=sp.Matrix(2,2,sp.symbols('a b c d'));B=sp.Matrix(2,2,sp.symbols('e f g h'))
def poly(M,w):return sum(int(c)*M[i]*M[j] for c,(i,j) in zip(w,pairs))
for name,g in t.groupby('method'):
    rounded=np.rint(g[labels].values).astype(int)
    print(name,'rounded matches',sum(sp.expand(poly(A,w)-A.det())==0 for w in rounded))
w=np.rint(vv:=t[t.method=='repaired'][labels].values).astype(int)
assert np.all(w==w[0])
q=poly(A,w[0]);assert q==A.det()
assert sp.expand(poly(B*A,w[0])-q*poly(B,w[0]))==0
print('rounded formula',q,'verified multiplicative')
def orth(n):
    x=r.uniform(-np.pi,np.pi,n);c=np.cos(x);s=np.sin(x)
    return np.stack([c,-s,s,c],1).reshape(-1,2,2)
U,V=orth(4096),orth(4096)
rows=[]
for ratio in [0,.0001,.001,.005,.01,.02,.05,.1,.3,1.]:
    X=(U@np.diag([1.,ratio])@V).reshape(-1,4)
    p=np.stack([X[:,i]*X[:,j] for i,j in pairs],1)@vv.T
    for j in range(32):
        rows.append([ratio,j,abs(p[:,j]-ratio).mean(),(p[:,j]<0).mean(),(abs(p[:,j])<.01).mean()])
d=pd.DataFrame(rows,columns=['ratio','seed','mae','negative','near_zero'])
d.to_csv('stress.csv',index=False)
print(d.groupby('ratio').mean().round(5))
