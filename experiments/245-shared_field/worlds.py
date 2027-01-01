from learner import *
def make(seed):
    r=np.random.default_rng(247000+seed)
    m=np.load(f'model{seed}.npz')
    def points(shape):
        t=r.uniform(-np.pi,np.pi,shape)
        return np.stack([np.cos(t),np.sin(t)],-1)
    def rotations(n):
        c,s=points((n,256)).transpose(2,0,1)
        return np.stack([c,-s,s,c],-1).reshape(n,256,2,2)
    def ortho(n):
        A=rotations(n)
        A[...,1]*=r.choice([-1,1],(n,256,1))
        return A
    def observe(A):
        x=points((8,*A.shape[:2]));y=action(A,x)+r.normal(0,.012,x.shape)
        F=np.zeros_like(A)
        for _ in range(36):F+=.95*((y-action(F,x))[...,None]*x[...,None,:]).mean(0)
        return F
    region=((np.arange(256)//16-seed)%16>=8).astype(int)
    Q=np.array([[[1,.48],[0,.89]],[[.9,0],[.42,-1]]])[region]
    def enc(x):
        out=[]
        for f in np.array_split(x.reshape(-1,16,2),max(1,x.size//4096)):
            a,b,*_=sample(r,1+f[...,0],f[...,1],.006)
            out.append(infer(a,b,m['w'],m['B'],8).mean(2))
        return np.concatenate(out).reshape(x.shape)
    # 16 single-action bridge demonstrations, 40 composite wave outcomes
    D=ortho(16);A=ortho(40);B=ortho(40)
    All=np.concatenate([D,B@A])
    X=points(All.shape[:2])*.12;Y=action(Q@All@np.linalg.inv(Q),X)
    origin=enc(np.zeros((128,2))).mean(0)
    z=(enc(np.concatenate([X,Y]))-origin)/.12
    np.savez(f'world{seed}.npz',D=observe(D),A=observe(A),B=observe(B),x=z[:56],y=z[56:],region=region)
if __name__=='__main__':
    with Pool(3) as pool:pool.map(make,range(1,17))
