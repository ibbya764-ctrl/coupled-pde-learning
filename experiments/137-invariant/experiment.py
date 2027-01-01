from rich import *
def norm(x):
    return np.linalg.norm(x,axis=-1)
def setup(seed):
    r=np.random.default_rng(8300000+seed)
    Q=np.linalg.qr(r.normal(size=(4,4)))[0]
    def enc(m,s=.005):
        y=m.reshape(*m.shape[:-2],4)@Q
        return y+r.normal(0,s,y.shape) if s else y
    def dec(y):return (y@Q.T).reshape(*y.shape[:-1],2,2)
    return r,enc,dec
def train(r,enc,kind,regime='ordinary',epochs=1350):
    n=4096
    A,B=[family(r,n,kind)[r.permutation(n)] for _ in range(2)]
    C=B@A if regime=='ordinary' else (B@A+A@B)/2
    X,Y,Z=[enc(m).reshape(64,8,8,4) for m in [A,B,C]]
    return learn(feat(X,Y,'pairs'),Z,epochs,False).reshape(8,8,4,4,4)
def compose(W,x,y):
    return np.einsum('...ijk,...i,...j->...k',W,x,y)
def linear(W,x):
    return np.concatenate([np.einsum('...ijk,...i->...kj',W,x),np.einsum('...ijk,...j->...ki',W,x)],-2)
def settle(L,b,steps=160,share=False):
    # Relax candidate code until left and right prediction errors are small.
    M=L.swapaxes(-2,-1)@L
    v=(L.swapaxes(-2,-1)@b[...,None])[...,0]
    scale=1.2/(.001+np.trace(M,axis1=-2,axis2=-1)[...,None])
    u=np.zeros_like(v);speed=0
    for _ in range(steps):
        speed=.65*speed+scale*(v-(M@u[...,None])[...,0])
        u+=speed
        if share:u=diffuse(u)
    return u
def neutral(W,x):
    L=linear(W,x);b=np.concatenate([x,x],-1)
    return settle(L,b,share=True).mean((0,1))
def run(seed):
    r,enc,dec=setup(seed);rows=[]
    candidates=enc(family(r,64,'new').reshape(8,8,2,2))
    A=family(r,64,'new').reshape(8,8,2,2)
    B=family(r,64,'new').reshape(8,8,2,2)
    # Keep the ordinary test well conditioned, use a separate singular stress test.
    bad=np.linalg.cond(A)>4;A[bad]=rot(r.uniform(-3,3,bad.sum()))
    S=A.copy();S[...,1,:]=S[...,0,:]*.6
    tests=[('regular',A),('mirror',A*np.array([[-1],[1]])),('singular',S)]
    inp=[enc(m) for k,m in tests];I=np.eye(2)
    for kind in ['circle','train','rich']:
        W=train(r,enc,kind)
        e=neutral(W,candidates)
        for (name,X),x in zip(tests,inp):
            L=linear(W,x);target=np.tile(e,2)
            u=settle(L,target)
            internal=norm((L@u[...,None])[...,0]-target)/2
            Y=dec(u)
            real=np.sqrt((((Y@X-I)**2+(X@Y-I)**2).sum((-1,-2)))/4)
            identity=np.sqrt(np.sum((dec(e)@B-B)**2+(B@dec(e)-B)**2)/(2*np.sum(B**2)))
            rows.append([seed,kind,name,identity,internal.mean(),real.mean(),(internal<.05).mean(),(real<.05).mean(),((internal<.05)&(real>=.05)).mean()])
    return rows
def save(fn,path,cols):
    with Pool(5) as pool:res=pool.map(fn,range(32))
    with open(path+'.csv','w') as f:
        w=csv.writer(f);w.writerow(cols.split())
        for a in res:w.writerows(a)
if __name__=='__main__':save(run,'inverse','seed train case identity imagined actual accepted success false_accept')
