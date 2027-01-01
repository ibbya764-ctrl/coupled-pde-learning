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
    if kind in ('remix','ramp'):reg=(((i-phase)%16//4+j//4)%2)==0
    if kind=='three':reg=((i-phase)%16//4+j//4)%3
    if kind=='curved':reg=np.sin((i-phase)*np.pi/8)+np.cos(j*np.pi/4)>.2
    def samples(b,n):
        c=np.where(b.ravel(),.5,1.75)[:,None,None]
        if kind=="three":c=np.array([.5,1.125,1.75])[b.ravel(),None,None]
        if kind=="ramp" and b.dtype.kind=="f":c=b.ravel()[:,None,None]
        a,beta,g,h=r.uniform(-np.pi,np.pi,(4,256,n,1))
        def at(t):
            p=np.cos(x-c*t+a)+.7*np.cos(2*(x-c*t)+g)
            q=np.cos(x+c*t+beta)+.7*np.cos(2*(x+c*t)+h)
            return np.concatenate([p+q,p-q],-1)*.5@basis
        def noise():
            N=r.normal(0,.65,(256,n,4));u=np.stack([np.cos(3*x),np.sin(3*x)])/2
            return np.concatenate([N[...,:2]@u,N[...,2:]@u],-1)@basis+r.normal(0,.025,(256,n,16))
        return at(0)+noise(),at(.83)+noise(),at(.83)
    second=np.roll(reg,2,axis=1) if kind=='patches' else np.rot90(reg)
    if kind=="remix":second=np.random.default_rng(735000+seed).permutation(reg.ravel()).reshape(16,16)
    if kind=="ramp":second=np.random.default_rng(735000+seed).permutation(np.tile(np.linspace(.55,1.70,16),16)).reshape(16,16)
    for b in [reg,second]:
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
def lap(A):
    return A[dst[0]]+A[dst[1]]+A[inv[0]]+A[inv[1]]-4*A
def run(seed,kind,mode,D=.14,gain=1.,save=False):
    rng=np.random.default_rng(389000+seed)
    G=np.zeros((256,16,16));B=rng.normal(0,.02,G.shape)
    a=np.zeros(256);b=a.copy()
    if mode.startswith('coherent'):B[:]=B[0].copy()
    if mode=='zero': B*=0
    rows=[];snap=[]
    H=np.zeros((2,256))
    for p,(X,Y,U,V,reg) in enumerate(world(seed,kind)):
        if p and mode in ("freeze","scramble"):
            a.fill(0)
            if mode=="scramble":B=B[:,:,rng.permutation(16)].copy()
        for t in range(81):
            F=G if mode in ['fixed','inhibit','excite','signed'] else G+a[:,None,None]*B
            if t in (0,4,8,16,24,32,48,64,80):
                z=reg-reg.mean()
                align=abs(z@a)/(np.linalg.norm(z)*np.linalg.norm(a-a.mean())+1e-12)
                rows.append([seed,kind,mode,D,gain,p,t,err(U@F,V),align,a.std(),err(U@G,V)])
                if save:snap.append([reg.copy(),a.copy()])
            if t==80:break
            x=X[:,t];e=Y[:,t]-predict(x,F)
            d=.85*x[:,:,None]*e[:,None,:]/(1+(x*x).sum(1)[:,None,None])
            if mode in ('inhibit','excite'):
                power=(F*F).sum((1,2))/8
                G+=d+.01*gain*a[:,None,None]*G
                a,b=a+.05*lap(a)+.1*(power-a-(b if mode=='inhibit' else 0)),b+.16*lap(b)+.1*(a-b)
            elif mode=='signed':
                c=np.exp(-np.maximum(0,H)/.025)
                loss=(e**2).sum(1)
                for j,k in enumerate(dst):
                    cross=((Y[:,t]-predict(x,F[k]))**2).sum(1)
                    reverse=((Y[k,t]-predict(x[k],F))**2).sum(1)
                    H[j]=.84*H[j]+.16*(cross+reverse-loss-loss[k])/12
                G+=d;G+=.14*flux(G,c);continue
            elif mode=='fixed':G+=d
            else:
                force=(e*predict(x,B)).sum(1)
                if p and mode in ("freeze","scramble"):
                    a+=gain*force/(1+(predict(x,B)**2).sum(1))-.015*a**3
                    a=np.clip(a,-2,2);continue
                step=d/(1+a[:,None,None]**2)
                G+=step;B+=a[:,None,None]*step
                B+=D*lap(B)
                if mode.endswith('wide') or mode in ('zero','freeze','scramble'):
                    for _ in range(4):B+=.2*lap(B)
                a+=(0 if mode in ('localwide','freeze','scramble') else .01)*lap(a)+gain*force/(1+(predict(x,B)**2).sum(1))-(.06 if mode=='factor' else .015)*a**3
                a=np.clip(a,-2,2)
            G+=D*lap(G)
    if save:np.save(f'{kind}_{mode}_{seed}.npy',snap)
    return rows
def job(args):return run(*args)
def execute(name,jobs):
    with Pool(5) as pool,open(name+'.csv','w') as f:
        w=csv.writer(f);w.writerow('seed kind mode D gain phase t error alignment spread base'.split())
        for r in pool.imap(job,jobs):w.writerows(r);f.flush()
if __name__=='__main__':
    execute('pilot',[(s,k,'factor',.14,g) for s in [301,302] for k in ['patches','bands','curved'] for g in [.25,.6,1,1.5]])
