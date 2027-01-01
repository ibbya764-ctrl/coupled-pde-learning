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
def run(seed,kind,method='learn',strength=.14,temperature=.025,record=False):
    F=np.zeros((256,16,16))
    state=np.zeros((2,256))
    perm=np.random.default_rng(258000+seed).permutation(512)
    rows=[];log=[]
    for phase,(X,Y,U,V,b) in enumerate(world(seed,kind)):
        same=b[None]==b[dst];edge=~(same.all(0)&same[0,inv[0]]&same[1,inv[1]])
        for t in range(81):
            c=np.exp(-state/temperature)
            if method=='fixed':c=np.ones_like(c)
            if method=='oracle':c=same.astype(float)
            if method=='shuffle':c=c.ravel()[perm].reshape(c.shape)
            if method=='mean':c=np.full_like(c,c.mean())
            if record:log.append(c.copy())
            if t in (0,4,8,16,32,48,64,80):
                p=U@F
                def score(mask):return err(p[mask],V[mask]) if mask.any() else np.nan
                rows.append([seed,kind,method,strength,phase,t,err(p,V),score(edge),score(~edge),c[same].mean() if same.any() else np.nan,c[~same].mean() if (~same).any() else np.nan])
            if t==80:break
            x=X[:,t];y=Y[:,t];e=y-predict(x,F)
            d=.85*x[:,:,None]*e[:,None,:]/(1+(x*x).sum(1)[:,None,None])
            if method!='fixed' and method!='oracle' and not (method=='frozen' and phase):
                loss=(e**2).sum(1)
                for a,k in enumerate(dst):
                    cross=((y-predict(x,F[k]))**2).sum(1)
                    reverse=((y[k]-predict(x[k],F))**2).sum(1)
                    harm=(cross+reverse-loss-loss[k])/12
                    state[a]=np.maximum(0,.84*state[a]+.16*harm)
            # c was computed from previous observations, before this sample
            F+=d
            if strength:F+=strength*flux(F,c)
        assert np.isfinite(F).all()
    return rows,np.array(log)
if __name__=='__main__':
 for mode,rate in [('fixed',0),('fixed',.02),('fixed',.14),('learn',.14),('oracle',.14)]:
    data,_=run(1,'bands',mode,rate)
    print(mode,rate,np.round(np.array([a[6:] for a in data])[7::8],3))
