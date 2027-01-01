from experiment import *
from itertools import combinations_with_replacement
from math import factorial
from functools import lru_cache
def unit(x):return x/np.maximum(norm(x)[...,None],1e-12)
@lru_cache(None)
def basis(n,d):
    idx=np.array(list(combinations_with_replacement(range(n),d)))
    scale=np.sqrt([factorial(d)/np.prod([factorial(int(c)) for c in np.bincount(i)]) for i in idx])
    return idx,scale
def features(x,d):
    idx,s=basis(x.shape[-1],d)
    v=x[:,idx[:,0]]
    for i in range(1,d):v=v*x[:,idx[:,i]]
    return v*s
def field(r,X,d,steps=300,isolate=False):
    z=unit(features(X,d));p=z.shape[1]
    z=z.reshape(16,-1,p)
    w=np.tile(unit(r.normal(size=p)),(16,1))
    # Local response energy, accelerated relaxation and diffusion
    speed=0
    for i in range(steps):
        g=(z.swapaxes(1,2)@(z@w[...,None]))[...,0]/z.shape[1]
        speed=.68*speed-min(.22*p,5)*g
        w=w+speed
        if not isolate:w=diffuse(w.reshape(4,4,p)).reshape(16,p)
        w=unit(w)
    return unit(w.mean(0))
def setup_n(seed,n):
    r=np.random.default_rng(seed);m=n*n
    Q=np.linalg.qr(r.normal(size=(m,m)))[0]
    def sample(N):return (unit(r.normal(size=(N,m)))*np.sqrt(n)).reshape(-1,n,n)
    def enc(x,noise=0):
        y=x.reshape(-1,m)@Q
        return y+r.normal(0,noise,y.shape) if noise else y
    A,B=sample(4096),sample(4096)
    Z=enc(B@A,.005).reshape(64,8,8,m)
    X=enc(A,.005);Y=enc(B,.005);t=(X[:,:,None]*Y[:,None,:]).reshape(64,8,8,m*m)
    w=np.zeros((8,8,m*m,m))
    for i in range(1500):
        a,b=t[i%64],Z[i%64];res=b-np.einsum('ijk,ijkl->ijl',a,w)
        w=diffuse(w+.85*a[...,None]*res[...,None,:]/(.001+(a*a).sum(-1)[...,None,None]))
    W=w.reshape(8,8,m,m,m)
    e=neutral(W,enc(sample(64),.005).reshape(8,8,m))
    W=W.mean((0,1))
    codes=enc(sample(8192),.005)
    L=linear(W,codes);b=np.tile(e,2);U=settle(L,b,steps=96)
    fail=norm((L@U[...,None])[...,0]-b)
    return r,sample,enc,W,e,codes,fail,Q
def learn_all(r,e,codes,fail,isolated=False):
    idx=np.argsort(fail[:6144])[::-1][:1536];r.shuffle(idx)
    rank=np.argsort(fail[6144:]);opts=[]
    for d in [1,2,3]:
        w=field(r,codes[idx],d,isolate=isolated)
        y=features(codes[6144:],d)@w
        loss=(y[rank[-384:]]**2).mean()/(y[rank[:384]]**2).mean()
        w=w/(features(e[None],d)@w)[0]
        opts.append((loss,d,w))
    return min(opts,key=lambda a:a[0]),[v[0] for v in opts]
def test(seed):
    n=2+seed%2;r,sample,enc,W,e,x,f,Q=setup_n(9300000+seed,n)
    A=sample(2048);B=sample(2048);det=np.linalg.det(A);rows=[]
    for kind in ['field','isolated','shuffle']:
        (loss,d,w),scores=learn_all(r,e,x,r.permutation(f) if kind=='shuffle' else f,kind=='isolated')
        def score(a):return features(enc(a),d)@w
        y=score(A);c=score(B@A)
        rows.append([seed,n,kind,d,*scores,np.corrcoef(y,det)[0,1],norm(y-det)/norm(det),(y*det>0).mean(),norm(c-y*score(B))/norm(c)])
    return rows
if __name__=='__main__':
    with Pool(4) as pool:res=pool.map(test,range(32))
    with open('degree.csv','w') as f:
        w=csv.writer(f);w.writerow('seed n method degree linear quadratic cubic corr error orientation composition'.split())
        for rows in res:w.writerows(rows)
