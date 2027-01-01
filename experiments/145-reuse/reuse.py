import numpy as np,csv,itertools
from multiprocessing import Pool
from functools import lru_cache
bank={}
for seed,n,method,d,*coef in csv.reader(open('coeff.csv')):
    if method=='practised':
        n=int(n);assert n==int(d)
        bank[int(seed)//2,n]=np.array(coef,float)
@lru_cache(None)
def ids(n):return np.array(list(itertools.combinations_with_replacement(range(n*n),n)))
def teacher(X,seed):
    n=X.shape[-1];y=X.reshape(len(X),-1);idx=ids(n)
    out=y[:,idx[:,0]]
    for k in range(1,n):out*=y[:,idx[:,k]]
    return out@bank[seed,n]
def sample(r,n,m):
    return r.normal(size=(m,n,n))/np.sqrt(n)
def design(X,seed):
    cols=[]
    for i in range(3):
        for j in range(3):
            sub=np.delete(np.delete(X,i,axis=1),j,axis=2)
            cols.append(X[:,i,j]*teacher(sub,seed))
    return np.stack(cols,-1)
def fit(r,seed,shuffled=False):
    X=sample(r,3,2048);y=teacher(X,seed)
    if shuffled:y=r.permutation(y)
    f=design(X,seed).reshape(32,8,8,9);y=y.reshape(32,8,8)
    w=np.zeros((8,8,9))
    for t in range(640):
        a=f[t%32];e=y[t%32]-(a*w).sum(2)
        w+=.4*a*(e/(.0001+(a*a).sum(-1)))[...,None]
        w=.4*w+.15*sum(np.roll(w,s,j) for s in [-1,1] for j in [0,1])
    return w.mean((0,1)).reshape(3,3)
def learn_ratio(r,seed,n):
    X=sample(r,n,1024);a=teacher(X,seed)
    S=X.copy()
    for i in range(len(S)):
        u,v=r.choice(n,2,replace=False);S[i,[u,v]]=S[i,[v,u]]
    b=teacher(S,seed)
    return a@b/(a@a)
def recurrence(X,seed,q):
    # Recursively remove first remaining row and each possible column.
    # Cache shared subproblems. q is the learned multiplier per column step.
    n=X.shape[1]
    vals={c:teacher(X[:,-2:,list(c)],seed) for c in itertools.combinations(range(n),2)}
    for k in range(3,n+1):
        vals={c:sum((q**j)*X[:,n-k,col]*vals[c[:j]+c[j+1:]] for j,col in enumerate(c)) for c in itertools.combinations(range(n),k)}
    return vals[tuple(range(n))]
def stats(v,y):
    return [np.linalg.norm(v-y)/np.linalg.norm(y),np.mean(v*y>0)]
def trial(seed):
    r=np.random.default_rng(9600000+seed);w=fit(r,seed);bad=fit(r,seed,True)
    def slope(w):return (w[:,:-1]*w[:,1:]).sum()/(w[:,:-1]**2).sum()
    q=slope(w);s2=learn_ratio(r,seed,2);s3=learn_ratio(r,seed,3)
    X=sample(r,3,512);target=teacher(X,seed);fit_error=stats(design(X,seed)@w.ravel(),target)[0]
    rows=[]
    for n in [3,4,5,6,8]:
        X=sample(r,n,512);y=np.linalg.det(X)
        for key,a in [('step',q),('shuffled',np.clip(slope(bad),-1.2,1.2)),('positive',abs(q)),('swap2',s2),('swap3',s3),('fixed',-1.)]:
            out=recurrence(X,seed,a)
            rows.append([seed,n,key,a,fit_error,*stats(out,y),*w.ravel()])
    return rows
def save(fn,name,header):
    with Pool(4) as pool:res=pool.map(fn,range(32))
    with open(name+'.csv','w') as f:
        w=csv.writer(f);w.writerow(header.split())
        for rows in res:w.writerows(rows)
if __name__=='__main__':save(trial,'reuse','seed n method ratio fit_error error sign '+' '.join('w'+str(i) for i in range(9)))
