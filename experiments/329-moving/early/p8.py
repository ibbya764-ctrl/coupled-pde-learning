"""Pilot 8, seeds 1601-1616, whole-sheet version. What makes a sheet's own ways fall apart into the real kinds of change? Life only goes forwards, so 'off' is not the average"""
import sys;sys.path.insert(0,'..')
import numpy as np,itertools,time
from multiprocessing import Pool
import world
from medium import Sheet
from watch import laws,match
th=np.linspace(-np.pi/4,np.pi/4,61)
def turn(X,cost,K,tries=20):
    r=np.random.default_rng(0);best=(1e9,None)
    for _ in range(tries):
        B=np.linalg.qr(r.normal(0,1,(K,K)))[0]
        for _ in range(10):
            for i,j in itertools.combinations(range(K),2):
                Y=X@B;h=th[np.argmin([cost(Y[:,i]*np.cos(a)-Y[:,j]*np.sin(a))+cost(Y[:,i]*np.sin(a)+Y[:,j]*np.cos(a)) for a in th])];Q=np.eye(K);Q[i,i]=Q[j,j]=np.cos(h);Q[j,i]=-np.sin(h);Q[i,j]=np.sin(h);B=B@Q
        c=sum(cost((X@B)[:,i]) for i in range(K))
        if c<best[0]:best=(c,B)
    return X@best[1]
COST={'sum of sizes around the average':lambda y:np.abs(y).sum(),'sum of sizes around its own resting level':lambda y:np.abs(y-np.median(y)).sum(),
      'mostly at one level (count far from the fullest level)':lambda y:-np.max([np.exp(-((y-c)/.15)**2).sum() for c in np.linspace(y.min(),y.max(),40)])}
def f(a):
    seed,n=a;d=world.life(seed,16,n);s=Sheet(whole=True,seed=seed,shift=.1,floor=1e-3);s.live(d);W,C=laws(s,d);Z=W-W.mean(0);u,_,_=np.linalg.svd(Z,full_matrices=False);X=u[:,:3]*np.sqrt(len(W));o={k:match(turn(X,c,3),C[:,:3]) for k,c in COST.items()}
    r=np.random.default_rng(seed);o['any other turn']=np.mean([match(X@np.linalg.qr(r.normal(0,1,(3,3)))[0],C[:,:3]) for _ in range(20)]);return n,o
if __name__=='__main__':
    t=time.time()
    with Pool(4) as p:R=p.map(f,[(s,n) for n in(45,90) for s in range(1601,1609)],chunksize=1)
    for n in(45,90):
        print(n,'stretches of life')
        for k in R[0][1]:print('  ',k.ljust(56),np.round([o[k] for m,o in R if m==n],2),round(np.mean([o[k] for m,o in R if m==n]),3))
    print(round(time.time()-t),'s')
