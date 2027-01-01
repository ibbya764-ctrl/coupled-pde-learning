from physical import *
def make(seed):
    rand=np.random.default_rng(217000+seed)
    m=np.load(f'model{seed}.npz')
    mix=np.linalg.qr(rand.normal(size=(4,4)))[0]
    def sense(x):
        a=x.swapaxes(-2,-1).reshape(-1,16,2)*.16
        out=[]
        for f in np.array_split(a,max(1,len(a)//128)):
            u,v,*_=sample(rand,1+f[...,0],f[...,1],.003)
            out.append(infer(u,v,m['w'],m['B'],8).mean(2))
        return np.concatenate(out).reshape(*x.shape[:-2],4)/.16@mix
    origin=sense(np.zeros((256,2,2))).mean(0)
    def enc(x):return sense(x)-origin
    def draw(n,kind):
        t=rand.uniform(-np.pi,np.pi,(n,256))
        c,s=np.cos(t),np.sin(t)
        R=np.stack([c,-s,s,c],-1).reshape(n,256,2,2)
        if kind=='orth':R[...,1]*=rand.choice([-1,1],t.shape)[...,None]
        if kind=='shear':
            U=np.broadcast_to(np.eye(2),R.shape).copy()
            U[...,0,1]=rand.uniform(-.52,.52,t.shape)
            U[...,1,1]=rand.uniform(.72,1.17,t.shape)
            R=R@U
        return R
    data=dict(mix=mix,origin=origin)
    for k in ['orth','rot']:
        x,y=draw(8,k),draw(8,k)
        data[k]=np.stack([enc(x),enc(y),enc(y@x)])
    for k in ['orth','shear']:
        x,y,z=draw(3,k)
        data[k+'test']=np.stack([enc(f) for f in (x,y,z,y@x,x@y,z@y@x)])
        data[k+'true']=np.stack([y@x,x@y,z@y@x])
    np.savez(f'world{seed}.npz',**data)
if __name__=='__main__':
    with Pool(3) as pool:pool.map(make,range(1,17))
