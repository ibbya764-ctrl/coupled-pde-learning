from exchange import *
import pandas as pd
qs=pd.read_csv('pairing.csv').query('method=="field"').set_index('seed').ratio
def trial(seed):
    rng=np.random.default_rng(9830000+seed);q=qs[seed];rows=[]
    for n in [4,6,8]:
        A=sample(rng,n,256);thin=A.copy();thin[:,-1]=thin[:,0]+.001*A[:,-1]
        for label,X in [('normal',A),('thin',thin)]:
            y=np.linalg.det(X)
            basic=recurrence(X,seed,q)
            vals=[basic]+[recurrence(np.roll(X,-j,1),seed,q)*(-1)**(j*(n-1)) for j in range(1,n)]
            for method,out in [('recur',basic),('cycle',np.mean(vals,axis=0))]:
                rows.append([seed,n,label,method,*stats(out,y)])
            if n==8:continue
            T=rng.normal(size=(n,)*n)
            pairs=list(itertools.combinations(range(n),2))
            for method,k,links,steps in [('fixed',-1.,pairs,64),('learned',q,pairs,64),('half',-.5,pairs,64),('local',q,[(i,i+1) for i in range(n-1)],384)]:
                V=T.copy()
                for i in range(steps):V=sweep(V,k,links)
                out=response(X,V/V[tuple(range(n))])
                rows.append([seed,n,label,method,*stats(out,y)])
    return rows
if __name__=='__main__':save(trial,'stress','seed n case method error sign')
