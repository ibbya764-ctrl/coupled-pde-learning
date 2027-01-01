import numpy as np,csv
from multiprocessing import Pool
N=64
idx=np.arange(N).reshape(8,8)
nb=[np.roll(idx,d,j).ravel() for d in [-1,1] for j in [0,1]]
def diffuse(A,h):
    return (1-4*h)*A+h*(A[nb[0]]+A[nb[1]]+A[nb[2]]+A[nb[3]])
def setup(seed,reflect):
    r=np.random.default_rng(257000+seed)
    x=np.arange(8)*np.pi/4
    basis=np.linalg.qr(r.normal(size=(16,16)))[0]
    def params(offset):
        i=r.permutation(N)
        return (i%16+offset)*np.pi/8, (1-2*((i//16)%2)) if reflect else np.ones(N)
    def samples(ops,n,amplitude=False):
        a,b=r.uniform(-np.pi,np.pi,(2,N,n,1))
        amp=r.uniform(.35,1.65,(2,N,n,1)) if amplitude else np.ones((2,1,1,1))
        def at(a,b):
            p=amp[0]*np.cos(x+a);q=amp[1]*np.cos(x+b)
            return np.concatenate([p+q,p-q],-1)*.5@basis
        def noise():
            J=r.normal(0,.65,(N,n,4));u=np.stack([np.cos(3*x),np.sin(3*x)])/2
            return np.concatenate([J[...,:2]@u,J[...,2:]@u],-1)@basis+r.normal(0,.025,(N,n,16))
        start=at(a,b)
        for c,s in ops:
            a=s[:,None,None]*a-c[:,None,None]
            b=s[:,None,None]*b+c[:,None,None]
        end=at(a,b)
        return start+noise(),end+noise(),end,start
    return params,samples
def output(x,B):
    return (x[:,None,None,:]@B)[:,:,0]
def combine(a,B):
    return np.einsum('ni,nijk->njk',a,B)
def run(job):
    seed,n,k,T=job
    heat=diffuse;params,samples=setup(seed,n);tr=params(0);X,Y,_,_=samples([tr],T)
    B=np.random.default_rng(389000+seed).normal(0,.02,(k,N,16,16)).transpose(1,0,2,3).copy()
    G=np.zeros((N,16,16));a=np.zeros((N,k))
    for t in range(T):
        x=X[:,t]; R=output(x,B)
        e=Y[:,t]-(x[:,None,:]@G)[:,0]-(a[:,None,:]@R)[:,0]
        S=.85*x[:,:,None]*e[:,None,:]/((1+(x*x).sum(1))*(1+(a*a).sum(1)))[:,None,None]
        G=heat(G+S,.16)
        B=heat(B+a[:,:,None,None]*S[:,None],.16)
        for _ in range(4):B=heat(B,.2)
        a+=.7*(R@e[:,:,None])[:,:,0]/(1+(output(x,B)**2).sum((1,2)))[:,None]-.015*a**3
        a=np.clip(a,-2,2)
    def infer(x,y):
        z=np.zeros_like(a)
        for t in range(x.shape[1]):
            u=x[:,t];R=output(u,B)
            e=y[:,t]-(u[:,None,:]@G)[:,0]-(z[:,None,:]@R)[:,0]
            z+=.7*(R@e[:,:,None])[:,:,0]/(1+(R**2).sum((1,2)))[:,None]-.015*z**3
            z=np.clip(z,-2,2)
        return G+combine(z,B)
    ops=[params(j) for j in (.25,.5,.625)]
    A,C,D=[infer(*samples([op],80)[:2]) for op in ops]
    rng=np.random.default_rng(seed+96000)
    # Independent internal probes, no task labels
    def merge(F,H):
        u=rng.normal(size=(N,80,16))
        return infer(u,(u@F)@H)
    M=merge(A,C);R=merge(C,A)
    u=rng.normal(size=(N,80,16))
    I=infer(u,u)
    Inv=infer(u@A,u)
    L=merge(M,D);Q=merge(A,merge(C,D))
    def err(x,y):return np.linalg.norm(x-y)/np.linalg.norm(y)*100
    rows=[]
    for amp in [False,True]:
        x,_,y,v=samples(ops[:2],48,amp)
        p,_,q,_=samples(ops[:1],48,amp)
        h,_,j,_=samples(ops,48,amp)
        # reverse-order ground truth on the same probes by deriving combined phase
        (c,s),(d,t)=ops[:2]
        reverse=s*d+c
        forward=t*c+d
        different=abs(np.exp(1j*reverse)-np.exp(1j*forward))>1e-6
        # inverse applied to the clean transformed wave, with a fresh noisy panel below
        f,_,g,_=samples([(-s*c,s)],48,amp)
        rows.append([seed,n,amp,err(p@A,q),err(x@A@C,y),err(x@M,y),err(x@R,y),err(x@I,v),err(f@Inv,g),err(x@A@Inv,v),err(h@L,j),err(h@Q,j),err(h@L,h@Q),err(x@(G+((A-G)+(C-G))*.5),y),err(x@M,x@R),different.mean()])
    return rows
if __name__=='__main__':
    with Pool(4) as pool,open('results.csv','w') as f:
        w=csv.writer(f);w.writerow('seed reflection varying single sequential merged reversed identity inverse cancel left right associativity meanCode orderGap noncommuting'.split())
        for rows in pool.imap(run,[(s,n,4,320) for s in range(901,913) for n in [False,True]]):w.writerows(rows);f.flush()
