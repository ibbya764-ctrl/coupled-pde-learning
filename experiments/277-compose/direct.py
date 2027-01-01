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
        return z
    ops=[params(j) for j in (.25,.5,.625)]
    aa,cc,dd=[infer(*samples([op],80)[:2]) for op in ops]
    def act(z):return G+combine(z,B)
    def features(l,r):
        v=np.concatenate([np.ones((N,1)),l,r],1)
        return v[:,ii]*v[:,jj]
    ii,jj=np.triu_indices(9)
    def train(rule):
        weights=np.zeros((N,9 if rule=='linear' else 45,4))
        gen=np.random.default_rng(149000+seed)
        for step in range(800):
            l=gen.normal(size=(N,k));r=gen.normal(size=(N,k))
            x=gen.normal(size=(N,16))
            # Internally generated consequence of applying each hypothetical code
            R=output(x,B)
            base=(x[:,None,:]@G)[:,0]
            mid=base+(l[:,None,:]@R)[:,0]
            y=(mid[:,None,:]@G)[:,0]+(r[:,None,:]@output(mid,B))[:,0]
            phi=features(l,r)[:,:weights.shape[1]]
            z=(phi[:,None,:]@weights)[:,0]
            e=y-base-(z[:,None,:]@R)[:,0]
            change=(R@e[:,:,None])[:,:,0]/(.01+(R**2).sum((1,2)))[:,None]
            weights+=1.4*phi[:,:,None]*change[:,None,:]/(phi**2).sum(1)[:,None,None]
            if rule!='local':weights=diffuse(weights,.1)
        def apply(l,r):
            return (features(l,r)[:,None,:weights.shape[1]]@weights)[:,0]
        return apply
    net=train('full');lin=train('linear');local=train('local')
    m=net(aa,cc);rev=net(cc,aa)

    A,C,D=map(act,[aa,cc,dd])
    M=act(m);R=act(rev)
    L=act(net(m,dd));Q=act(net(aa,net(cc,dd)))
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

        f,_,g,_=samples([(-s*c,s)],48,amp)
        rows.append([seed,n,amp,err(p@A,q),err(x@A@C,y),err(x@M,y),err(x@R,y),err(x@act(lin(aa,cc)),y),err(x@act(local(aa,cc)),y),err(x@act(net(aa,cc[::-1])),y),err(h@L,j),err(h@Q,j),err(h@L,h@Q),err(x@(G+((A-G)+(C-G))*.5),y),err(x@M,x@R),different.mean()])
    return rows
if __name__=='__main__':
    with Pool(4) as pool,open('direct.csv','w') as f:
        w=csv.writer(f);w.writerow('seed reflection varying single sequential merged reversed linear local shuffle left right associativity meanCode orderGap noncommuting'.split())
        for rows in pool.imap(run,[(s,n,4,320) for s in range(921,933) for n in [False,True]]):w.writerows(rows);f.flush()
