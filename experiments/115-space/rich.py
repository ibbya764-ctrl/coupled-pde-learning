import numpy as np,csv
from multiprocessing import Pool
def rot(a):
    c=np.cos(a);s=np.sin(a)
    return np.stack([c,-s,s,c],-1).reshape(-1,2,2)
def family(r,n,kind):
    if kind=='circle':return rot(r.uniform(-np.pi,np.pi,n))
    m=rot(r.uniform(-np.pi,np.pi,n))
    if kind in ['train','rich']:
        # Single shears and rotations
        m[::2]=np.eye(2)
        m[::4,0,1]=r.uniform(-1,1,len(m[::4]))
        m[2::4,1,0]=r.uniform(-1,1,len(m[2::4]))
        if kind=='rich':
            t=r.uniform(-1,1,len(m[1::4]));m[1::4]=np.eye(2);m[1::4,0,0]+=t;m[1::4,1,1]-=t
    else:
        m=m@np.eye(2)
        m[:,:,0]*=r.uniform(.65,1.35,n)[:,None]
        m[:,:,1]*=r.uniform(.65,1.35,n)[:,None]
        m[:,0,1]+=r.uniform(-.5,.5,n)
        if kind=='reflect':m[:,0,:]*=-1
    return m
def diffuse(w):
    return .4*w+.15*sum(np.roll(w,s,j) for s in (1,-1) for j in (0,1))
def learn(x,y,epochs,isolated):
    # Separate sites see different examples. Each has a local map coupled to neighbours.
    w=np.zeros((8,8,x.shape[-1],4))
    for epoch in range(epochs):
        a,b=x[epoch%len(x)],y[epoch%len(x)]
        e=b-np.einsum('ijk,ijkl->ijl',a,w)
        w=w+.85*a[...,None]*e[...,None,:]/(.001+(a*a).sum(-1)[...,None,None])
        if not isolated:w=diffuse(w)
    return w
def feat(x,y,method):
    if method=='pairs':return (x[...,None]*y[...,None,:]).reshape(*x.shape[:-1],16)
    return np.concatenate([x,y,np.ones_like(x[...,:1])],-1)
def run(seed):
    r=np.random.default_rng(seed+3860000);rows=[]
    # Probe directions and channel coordinates change on each layout
    basis=rot(r.uniform(0,6.28,1))[0]
    mix=np.linalg.qr(r.normal(size=(4,4)))[0]
    def encode(m,noise=.005):
        z=(m@basis).reshape(*m.shape[:-2],4)@mix
        return z+r.normal(0,noise,z.shape)
    def decode(z):return (z@mix.T).reshape(*z.shape[:-1],2,2)@basis.T
    def rel(a,b):return np.linalg.norm(a-b)/np.linalg.norm(b)
    # Unordered circle. Projection only for measuring geometry and plotting.
    angle=r.permutation(np.arange(64))*2*np.pi/64
    q=encode(rot(angle));q-=q.mean(0)
    _,s,V=np.linalg.svd(q,full_matrices=False);points=q@V[:2].T
    target=np.argsort(angle);around=np.argsort(np.arctan2(points[:,1],points[:,0]))
    def edges(p):return {tuple(sorted((i,j))) for i,j in zip(p,np.roll(p,1))}
    recovery=len(edges(around)&edges(target))/64
    # Analogy from one observed turn, working in the recovered plane
    i,j=target[0],target[7]
    a,b=points[i],points[j]
    C=np.array([[a@b,a[0]*b[1]-a[1]*b[0]],[a[1]*b[0]-a[0]*b[1],a@b]])/(a@a)
    test=np.delete(target,[0,7,57])
    truth=rot(angle[test]+7*np.pi/32)
    rows.append([seed,'circle','plane',1,rel(decode((points[test]@C)@V[:2]),truth),recovery,(s[:2]**2).sum()/(s**2).sum()])
    rows.append([seed,'circle','shift',1,rel(decode(q[test]+q[j]-q[i]),truth),recovery,0])
    if seed==0:np.savez('ring2.npz',angle=angle,points=points,around=around)
    tests={kind:family(r,4*64,kind).reshape(4,8,8,2,2) for kind in ['circle','new','reflect']}
    for train in ['train','rich']:
        n=64*64
        A=family(r,n,train)[r.permutation(n)];B=family(r,n,train)[r.permutation(n)]
        X,Y,Z=[encode(m).reshape(64,8,8,4) for m in [A,B,B@A]]
        for method in (['pairs'] if train=='train' else ['pairs','isolated','symmetric']):
            mode='linear' if method=='linear' else 'pairs'
            def F(a,b):return (feat(a,b,mode)+feat(b,a,mode))/2 if method=='symmetric' else feat(a,b,mode)
            w=learn(F(X,Y),Z,1350,method=='isolated')
            def act(a,b):return np.einsum('ijk,ijkl->ijl',F(a,b),w)
            for kind,M in tests.items():
                z=encode(M);out=z[0];truth=M[0]
                for k in range(1,4):
                    out=act(out,z[k]);truth=M[k]@truth
                    if k in [1,3]:
                        gap=rel(decode(out)-decode(act(z[1],z[0])),truth-M[0]@M[1]) if k==1 and kind!='circle' else -1
                        rows.append([seed,kind,train+'_'+method,k+1,rel(decode(out),truth),gap,0])
    return rows
if __name__=='__main__':
    with Pool(5) as pool:res=pool.map(run,range(32))
    with open('rich.csv','w') as f:
        w=csv.writer(f);w.writerow('seed case method length error diagnostic variance'.split())
        for a in res:w.writerows(a)
