import numpy as np,csv
from multiprocessing import Pool
from common import err
grid=np.arange(256).reshape(16,16)
dst=np.stack([np.roll(grid,-1,j).ravel() for j in (0,1)])
inv=np.stack([np.roll(grid,1,j).ravel() for j in (0,1)])
def world(seed,kind='bands'):
    r=np.random.default_rng(257000+seed)
    x=np.arange(8)*np.pi/4
    basis=np.linalg.qr(r.normal(size=(16,16)))[0]
    phase=r.integers(16)
    i,j=np.indices((16,16))
    if kind=='bands':reg=(i-phase)%16<8
    if kind=='patches':reg=(((i-phase)%16//4+j//4)%2)==0
    if kind=='uniform':reg=i<16
    if kind=='random':reg=r.random((16,16))<.5
    if kind=='curved':reg=np.sin((i-phase)*np.pi/8)+np.cos(j*np.pi/4)>.2
    def samples(b,n):
        c=np.where(b.ravel(),.5,1.75)[:,None,None]
        a,beta,g,h=r.uniform(-np.pi,np.pi,(4,256,n,1))
        def at(t):
            p=np.cos(x-c*t+a)+.7*np.cos(2*(x-c*t)+g)
            q=np.cos(x+c*t+beta)+.7*np.cos(2*(x+c*t)+h)
            return np.concatenate([p+q,p-q],-1)*.5@basis
        def noise():
            N=r.normal(0,.65,(256,n,4));u=np.stack([np.cos(3*x),np.sin(3*x)])/2
            return np.concatenate([N[...,:2]@u,N[...,2:]@u],-1)@basis+r.normal(0,.025,(256,n,16))
        return at(0)+noise(),at(.83)+noise(),at(.83)
    for b in [reg,np.roll(reg,2,axis=1) if kind=='patches' else np.rot90(reg)]:
        X,Y,_=samples(b,80)
        U,_,V=samples(b,32)
        yield X,Y,U,V,b.ravel()
def predict(X,F):return (X[:,None,:]@F)[:,0]
def flux(A,c):
    out=np.zeros_like(A)
    for a in (0,1):
        v=c[a,:,None,None]*(A[dst[a]]-A)
        out+=v-v[inv[a]]
    return out
def dist(A):
    return np.stack([np.square(A[k]-A).sum((1,2)) for k in dst])
def experiment(seed,kind,mode):
    F=np.zeros((256,16,16));M=F.copy();H=np.zeros((2,256))
    rows=[]
    for p,(X,Y,U,V,b) in enumerate(world(seed,kind.removeprefix('matched_'))):
        same=b[None]==b[dst]
        for t in range(81):
            if mode=='error':c=np.exp(-H/.025)
            elif mode=='direct':c=np.exp(-dist(F))
            elif mode=='signed':c=np.exp(-np.maximum(H,0)/.025)
            elif mode=='mix':c=np.exp(-.5*(dist(F)+H/.025))
            elif mode=='trace':c=np.exp(-dist(M)/2)
            elif mode=='split':c=np.exp(-dist(M)-.65*dist(F-M))
            elif mode=='align':c=np.exp(-np.maximum(0,np.stack([((F[k]-F)*(M[k]-M)).sum((1,2)) for k in dst])))
            elif mode=='average':c=np.exp(-H)
            elif mode=='soft':c=1/(1+dist(F)**2)
            elif mode=='fixed':c=np.ones_like(H)
            else:
                cost=dist(M)
                if mode=='both':cost+=H/.025
                if mode=='fast':cost+=dist(F-M)
                if mode=='linear':cost=dist(2*F-M)
                c=np.exp(-cost)
            if p==0 and kind.startswith('matched_'):c=np.exp(-dist(F))
            if t in (0,4,8,16,24,32,48,64,80):
                rows.append([seed,kind,mode,p,t,err(U@F,V),c[same].mean(),c[~same].mean() if (~same).any() else np.nan])
            if t==80:break
            x=X[:,t];y=Y[:,t];e=y-predict(x,F)
            if mode=='average':H+=.16*(dist(F)-H)
            if mode in ('error','both','signed','mix'):
                loss=(e**2).sum(1)
                for a,k in enumerate(dst):
                    cross=((y-predict(x,F[k]))**2).sum(1)
                    reverse=((y[k]-predict(x[k],F))**2).sum(1)
                    H[a]=np.maximum(-np.inf if mode=='signed' else 0,.84*H[a]+.16*(cross+reverse-loss-loss[k])/12)
            d=.85*x[:,:,None]*e[:,None,:]/(1+(x*x).sum(1)[:,None,None])
            if mode=='trace':M+=.12*(F-M)+d
            F+=d
            F+=.14*flux(F,c)
            if mode!='trace':M+=.12*(F-M)
    return rows
def trial(args):
    seed,kind,mode=args
    return experiment(seed,kind,mode)
if __name__=='__main__':
    import sys
    name,start,n,kinds,modes=sys.argv[1:]
    jobs=[(s,k,m) for s in range(int(start),int(start)+int(n)) for k in kinds.split(',') for m in modes.split(',')]
    with Pool(5) as pool,open(name+'.csv','w') as f:
        w=csv.writer(f);w.writerow('seed kind mode phase t error same different'.split())
        for rows in pool.imap(trial,jobs):
            w.writerows(rows);f.flush()
