import numpy as np,csv
from multiprocessing import Pool
N=64
idx=np.arange(N).reshape(8,8)
nb=[np.roll(idx,d,j).ravel() for d in [-1,1] for j in [0,1]]
def heat(A,h):
    return (1-4*h)*A+h*(A[nb[0]]+A[nb[1]]+A[nb[2]]+A[nb[3]])
def world(seed,n,T):
    linear=n<0;n=abs(n)
    r=np.random.default_rng(257000+seed)
    x=np.arange(8)*np.pi/4
    basis=np.linalg.qr(r.normal(size=(16,16)))[0]
    train=np.linspace(.5,1.75,n)[np.argsort(r.random(N))%n]
    test=r.permutation(np.tile(np.linspace(.55,1.70,16),4))
    assert np.min(abs(train[:,None]-test))>1e-5
    def samples(b,n):
        c=b[:,None,None]
        a,beta,g,h=r.uniform(-np.pi,np.pi,(4,N,n,1))
        def at(t):
            def wave(v):
                p=np.cos(x-v*t+a)+.7*np.cos(2*(x-v*t)+g)
                q=np.cos(x+v*t+beta)+.7*np.cos(2*(x+v*t)+h)
                return np.concatenate([p+q,p-q],-1)*.5@basis
            if linear:return ((1.75-c)*wave(.5)+(c-.5)*wave(1.75))/1.25
            return wave(c)
        def noise():
            J=r.normal(0,.65,(N,n,4));u=np.stack([np.cos(3*x),np.sin(3*x)])/2
            return np.concatenate([J[...,:2]@u,J[...,2:]@u],-1)@basis+r.normal(0,.025,(N,n,16))
        return at(0)+noise(),at(.83)+noise(),at(.83)
    X,Y,_=samples(train,T)
    W,Z,_=samples(test,80)
    U,_,V=samples(test,32)
    return X,Y,W,Z,U,V,train,test
def output(x,B):
    return (x[:,None,None,:]@B)[:,:,0]
def combine(a,B):
    return np.einsum('ni,nijk->njk',a,B)
def run(job):
    seed,n,k,T=job
    X,Y,W,Z,U,V,tr,te=world(seed,n,T)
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
    center=a.mean(0)
    _,s,Q=np.linalg.svd(a-center,full_matrices=False)
    rows=[]
    for rank in sorted(set([1,2,k])&set(range(1,k+1))):
        P=Q[:rank].T@Q[:rank]
        z=np.zeros_like(a)
        for t in range(81):
            if t in [0,4,8,16,32,80]:
                error=np.linalg.norm(U@(G+combine(z,B))-V)/np.linalg.norm(V)
                rows.append([seed,n,k,rank,t,error,*np.pad(s*s/(s@s),(0,4-k))])
            if t==80:break
            x=W[:,t];R=output(x,B)
            e=Z[:,t]-(x[:,None,:]@G)[:,0]-(z[:,None,:]@R)[:,0]
            z+=.7*(R@e[:,:,None])[:,:,0]/(1+(R**2).sum((1,2)))[:,None]-.015*z**3
            z=np.clip(z,-2,2)
            if rank<k:z=center+(z-center)@P
    np.savez(f'codes_{seed}_{n}_{k}.npz',tr=tr,te=te,a=a,z=z,Q=Q)
    return rows
def batch(name,seeds,cases,T):
    with Pool(4) as pool,open(name+'.csv','w') as f:
        w=csv.writer(f);w.writerow('seed speeds channels rank step err pc1 pc2 pc3 pc4'.split())
        for rows in pool.imap(run,[(s,n,k,T) for s in seeds for n,k in cases]):w.writerows(rows);f.flush()
if __name__=='__main__':batch('pilot',[600],[(n,k) for n in [2,5] for k in [1,2,4]],320)
