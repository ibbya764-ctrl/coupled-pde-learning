from period import *
def dense(seed,G,B):
    r=np.random.default_rng(257000+seed)
    x=np.arange(8)*np.pi/4
    basis=np.linalg.qr(r.normal(size=(16,16)))[0]
    r=np.random.default_rng(88000+seed)
    i=r.permutation(256);params=(np.stack([i//16,i%16],1)+.5)*np.pi/8
    G=np.tile(G,(4,1,1));B=np.tile(B,(4,1,1,1))
    z=np.zeros((256,4))
    for t in range(80):
        a,beta=r.uniform(-np.pi,np.pi,(2,256,1))
        def at(h):
            p=np.cos(x-params[:,0,None]*h+a);q=np.cos(x+params[:,1,None]*h+beta)
            return np.concatenate([p+q,p-q],-1)*.5@basis
        def noise():
            J=r.normal(0,.65,(256,4));u=np.stack([np.cos(3*x),np.sin(3*x)])/2
            return np.concatenate([J[...,:2]@u,J[...,2:]@u],-1)@basis+r.normal(0,.025,(256,16))
        W=at(0)+noise();Z=at(1)+noise()
        R=output(W,B);e=Z-(W[:,None,:]@G)[:,0]-(z[:,None,:]@R)[:,0]
        z+=.7*(R@e[:,:,None])[:,:,0]/(1+(R**2).sum((1,2)))[:,None]-.015*z**3
        z=np.clip(z,-2,2)
    np.savez(f'dense_{seed}.npz',z=z,params=params)
def probe(seed):
    n='pair';k=4;T=320
    X,Y,W,Z,U,V,tr,te=world(seed,n,T)
    B=np.random.default_rng(389000+seed).normal(0,.02,(k,N,16,16)).transpose(1,0,2,3).copy()
    G=np.zeros((N,16,16));a=np.zeros((N,k))
    for t in range(T):
        x=X[:,t]; R=output(x,B)
        e=Y[:,t]-(x[:,None,:]@G)[:,0]-(a[:,None,:]@R)[:,0]
        S=.85*x[:,:,None]*e[:,None,:]/((1+(x*x).sum(1))*(1+(a*a).sum(1)))[:,None,None]
        G=diffuse(G+S,.16)
        B=diffuse(B+a[:,:,None,None]*S[:,None],.16)
        for _ in range(4):B=diffuse(B,.2)
        a+=.7*(R@e[:,:,None])[:,:,0]/(1+(output(x,B)**2).sum((1,2)))[:,None]-.015*a**3
        a=np.clip(a,-2,2)
    assert np.allclose(a,np.load(f'codes_{seed}_pair_4.npz')['a'])
    dense(seed,G,B)
if __name__=='__main__':
    with Pool(4) as p:p.map(probe,range(801,813))
