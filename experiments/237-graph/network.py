from predict import *
def run(z,F,now,seed,write='none',modes=('base','history','permuted','ring','instant'),k=16):
    rng=np.random.default_rng(233000+seed)
    bias=rng.uniform(.30,.65,(k,1))
    W=np.zeros((k,256,2,2));mass=np.zeros((k,256))
    ii,jj=np.triu_indices(k,1);edges=np.zeros((256,len(ii)));idx=np.arange(k);G=np.zeros((256,k,k))
    P={m:np.zeros_like(z[:-1]) for m in modes}
    def spread(a,mode):
        if mode in ('base','none'):return a
        if mode=='ring':return .76*a+.12*(np.roll(a,1,0)+np.roll(a,-1,0))
        if mode=='instant':
            B=reward.copy();B[:,idx,idx]=0
            B/=np.maximum(.15,B.sum(2).max(1))[:,None,None]
        elif mode=='permuted':B=H[:,order][:,:,order]
        else:B=H
        delta=(B@a.T[...,None])[...,0]-B.sum(2)*a.T
        return a+.24*delta.T
    for t,(x,y) in enumerate(zip(z[:-2],z[1:-1])):
        e=((action(W,x)-y)**2).sum(-1)/.14**2
        for _ in range(4):e=smooth(e)
        a=np.exp(-e/.052)
        # Co-success promotes an edge; one-sided success weakens it.
        v=(a*np.minimum(mass,1)).T
        reward=v[:,:,None]*v[:,None,:]
        G[:,ii,jj]=edges;G[:,jj,ii]=edges
        H=G/np.maximum(.15,G.sum(2).max(1))[:,None,None]
        order=rng.permutation(k)
        p=action(W,y)
        for mode in modes:
            q=spread(mass*a,mode)
            P[mode][t+1]=(now[t]+(q[...,None]*p).sum(0))/(1+q.sum(0)[:,None])
        d=((F[t]-W)**2).sum((-1,-2))
        cost=smooth(d)*np.minimum(mass,1)+bias*np.maximum(0,1-mass)
        u=np.exp((cost.min(0)-cost)/.012);u/=u.sum(0)
        for _ in range(3):u=smooth(u)
        u/=u.sum(0)
        u=spread(u,write)
        mass+=u
        W+=(u/np.maximum(mass,1e-12))[...,None,None]*(F[t]-W)
        edges*=.99
        edges+=.12*(1.4*reward[:,ii,jj]-.2*(v[:,ii]+v[:,jj]))
        np.maximum(edges,0,out=edges)
    assert np.min(mass)>=0 and np.allclose(mass.sum(0),len(z)-2)
    return P
def test(seed):
    d=np.load(f'../sheet/mixed{seed}.npz');c=np.load(f'../sheet/cache{seed}.npz')
    args=(d['z'],c['F'],c['now'],seed)
    P=run(*args)
    assert np.allclose(P['base'],np.load(f'../sheet/factor{seed}.npz')['smooth'])
    for w in ['history','permuted']:
        P[w+'_write']=run(*args,write=w,modes=['base'])['base']
    age=d['age'][:,d['region']];keep=(age==1)&(d['visit'][:,d['region']]>1)
    return np.array([[np.linalg.norm((p-d['z'][1:])[g])/np.linalg.norm(d['z'][1:][g]) for g in [keep,slice(1,None)]] for p in P.values()])
if __name__=='__main__':
    with Pool(2) as pool:print(np.mean(pool.map(test,range(1,5)),axis=0))
