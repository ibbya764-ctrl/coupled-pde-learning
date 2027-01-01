import numpy as np,csv
from multiprocessing import Pool
from scipy.spatial.distance import pdist,squareform
from scipy.sparse.csgraph import connected_components
def betti(adj):
    # Over F2, each triangle removes at most one independent edge cycle.
    n=len(adj);m=int(adj.sum()//2)
    c=connected_components(adj,directed=False,return_labels=False)
    ix=np.zeros((n,n),int);ix[np.triu(adj,1)]=np.arange(m)
    f=np.triu(adj,1);piv={}
    for i,j in zip(*np.where(f)):
        for k in np.flatnonzero(f[i]&f[j]):
            col=(1<<int(ix[i,j]))|(1<<int(ix[j,k]))|(1<<int(ix[i,k]))
            while col:
                p=col.bit_length()-1
                if p not in piv:piv[p]=col;break
                col^=piv[p]
    return c,m-n+c-len(piv)
def trial(seed):
    rng=np.random.default_rng(5530000+seed);n=196;i=np.arange(n);t=i*2*np.pi/n;z=1-2*(i+.5)/n
    a=i*np.pi*(3-np.sqrt(5));s=np.sqrt(1-z*z)
    layouts={'ring':np.c_[np.cos(t),np.sin(t)],'sphere':np.c_[s*np.cos(a),s*np.sin(a),z],
    'two_cycles':np.c_[np.cos(14*t),np.sin(14*t),np.cos((i//14)*np.pi/7),np.sin((i//14)*np.pi/7)],
    'separate':np.c_[np.cos(2*t),np.sin(2*t),3*(i>=98)]}
    rows=[]
    for name,M in layouts.items():
        U=M[rng.permutation(n)]@np.linalg.qr(rng.normal(size=(12,12)))[0][:M.shape[1]]
        for missing in [0,.1,.25]:
            noise=.005;S=U[rng.choice(n,round(n*(1-missing)),replace=False)]
            D=squareform(pdist(S+rng.normal(0,noise,S.shape)))
            np.fill_diagonal(D,np.inf);base=np.median(D.min(1))
            for scale in [1.75,2,2.25,2.5,2.75,3.]:
                rows.append([seed,name,missing,scale,*betti(D<base*scale)])
    return rows
if __name__=='__main__':
    assert betti(np.ones((4,4),bool)^np.eye(4,dtype=bool))==(1,0)
    assert betti(np.abs(np.subtract.outer(np.arange(4),np.arange(4)))%2==1)==(1,1)
    with Pool(3) as pool:res=pool.map(trial,range(32))
    with open('missing.csv','w') as f:
        w=csv.writer(f);w.writerow('seed case missing scale components loops'.split())
        for rows in res:w.writerows(rows)
