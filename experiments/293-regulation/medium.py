import numpy as np,csv
from multiprocessing import Pool
N=64
idx=np.arange(N).reshape(8,8)
nb=[np.roll(idx,d,j).ravel() for d in [-1,1] for j in [0,1]]
def diffuse(A,h):
    return (1-4*h)*A+h*(A[nb[0]]+A[nb[1]]+A[nb[2]]+A[nb[3]])
def setup(seed,reflect,twist=False):
    rng=np.random.default_rng(77300+seed)
    mix=np.linalg.qr(rng.normal(size=(16,16)))[0]
    u=np.arange(8)*np.pi/4
    theta=rng.uniform(-np.pi,np.pi,N)
    sign=rng.choice([-1,1],N) if reflect else np.ones(N)
    # 4 signal components in a common world. Only the simulator sees frames.
    def render(a,b):
        p=np.cos(u+a[...,None]);q=np.cos(u+b[...,None])
        return .5*np.concatenate([p+q,p-q],axis=-1)@mix
    def noise(shape):
        h=np.stack([np.cos(3*u),np.sin(3*u)])/2
        j=rng.normal(0,.65,(*shape,4))
        return np.concatenate([j[...,:2]@h,j[...,2:]@h],-1)@mix+rng.normal(0,.025,(*shape,16))
    def train(t):
        axis=rng.integers(0,2,t);shift=rng.integers(0,2,t)
        # alternate disjoint matchings of adjacent sites
        pair=np.array([np.roll(np.take(np.roll(idx,s,axis=d),np.arange(8)^1,axis=d),-s,axis=d).ravel() for d in (0,1) for s in (0,1)])[axis*2+shift]
        source=np.minimum(pair,np.arange(N))
        a,b=[np.take_along_axis(rng.uniform(-np.pi,np.pi,(t,N)),source,axis=1) for _ in range(2)]
        if twist:
            seam=((pair%8)==0)&(np.arange(N)%8==7)
            if twist=="point":seam&=(np.arange(N)==7)
            if twist=="double":seam|=((pair%8)==4)&(np.arange(N)%8==3)
            a=np.where(seam,-a,a)
        x=render(sign*a-theta,sign*b+theta)+noise((t,N))
        return pair,x
    def test(n):
        a,b=rng.uniform(-np.pi,np.pi,(2,n,1))
        y=render(sign*a-theta,sign*b+theta)
        return y+noise((n,N)),y
    def panel(n):
        a,b=rng.uniform(-np.pi,np.pi,(2,n,1))
        y=render(sign*a-theta,sign*b+theta)
        rev=render(-sign*a-theta,sign*b+theta)
        return y+noise((n,N)),y,rev
    return train,panel,theta,sign
def fit(pair,x,k,seed,method,leak=0,alpha=1,gamma=0):
    rng=np.random.default_rng(seed+896)
    W=rng.normal(0,.1,(N,16,k))
    for t,(j,v) in enumerate(zip(pair,x)):
        h=(v[:,None,:]@W)[:,0]
        if method=='shuffle':h=h[rng.permutation(N)]
        if method=='off':j=np.arange(N)
        u=h+alpha*(h[j]-h)
        e=v-(W@u[:,:,None])[:,:,0]
        eta=.08 if t<len(pair)*.75 else .012
        W*=1-eta*leak
        W+=eta*(e[:,:,None]*u[:,None,:]+gamma*v[:,:,None]*(u-h)[:,None,:])/(1+(u*u).sum(1))[:,None,None]
    return W
def measure(W,x,y):
    # Held-out all-pairs decoder to inspect the alignment left in W
    h=np.einsum('nsi,sik->nsk',x,W)
    d=abs(np.indices((8,8)).reshape(2,N,1)-np.indices((8,8)).reshape(2,1,N))
    dist=np.minimum(d,8-d).sum(0)
    m=np.einsum('nsk,dik->nsdi',h,W,optimize=True)
    loss=((m-y[:,None])**2).sum((0,3))/np.sum(y[:,0]**2)
    return np.array([np.sqrt(loss[dist==i].mean())*100 for i in range(9)])
if __name__=='__main__':
    for s in [1,2]:
        train,test,_,_=setup(s,True)
        pair,x=train(4000);u,y=test(24)
        for k in [4,8,16]:
            W=fit(pair,x,k,s,'on')
            print(s,k,measure(W,u,y).round(1),np.linalg.svd(W[0],compute_uv=False).round(2))
