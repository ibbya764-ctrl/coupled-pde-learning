from concepts import *
def run2(seed):
    r=np.random.default_rng(3970000+seed)
    mix=np.linalg.qr(r.normal(size=(4,4)))[0]
    def encode(x,noise=.005):
        return np.concatenate([np.cos(x),np.sin(x)],-1)@mix+r.normal(0,noise,x.shape[:-1]+(4,))
    grid=np.indices((16,16)).reshape(2,-1).T[r.permutation(256)]
    u=encode(grid*2*np.pi/16)
    d=np.linalg.norm(u[:,None]-u[None,:],axis=-1)
    dif=abs(grid[:,None]-grid[None,:])
    adj=np.minimum(dif,16-dif).sum(-1)==1
    idx=np.argsort(d,axis=1)[:,1:5]
    neighbours=adj[np.arange(256)[:,None],idx].mean()
    evals=np.linalg.svd(u-u.mean(0),compute_uv=False)**2
    if seed==0:np.savez('torus.npz',grid=grid,idx=idx,u=u)
    a,b=r.uniform(0,2*np.pi,(2,64,8,8,2))
    test=r.uniform(0,2*np.pi,(4,8,8,2))
    t=encode(test);rows=[]
    for mode in ['free','locked']:
        if mode=='locked':
            a[...,1]=a[...,0];b[...,1]=b[...,0]
        X=feat(encode(a),encode(b),'pairs')
        w=learn(X,encode(a+b),640)
        out=t[0]
        for j in range(1,4):
            out=np.einsum('ijk,ijkl->ijl',feat(out,t[j],'pairs'),w)
            truth=encode(test[:j+1].sum(0),0)
            if j in [1,3]:rows.append([seed,mode,j+1,np.linalg.norm(out-truth)/np.linalg.norm(truth),neighbours,evals[:2].sum()/evals.sum()])
    return rows
if __name__=='__main__':
    with Pool(5) as pool:res=pool.map(run2,range(32))
    with open('cycles.csv','w') as f:
        w=csv.writer(f);w.writerow('seed training length error neighbours plane_variance'.split())
        for a in res:w.writerows(a)
