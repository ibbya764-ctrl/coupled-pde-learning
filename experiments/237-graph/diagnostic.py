from predict import *
def run(z,F,now,seed,write='none',modes=('base','history','permuted','ring','instant'),k=16):
    rng=np.random.default_rng(233000+seed)
    bias=rng.uniform(.30,.65,(k,1))
    W=np.zeros((k,256,2,2));mass=np.zeros((k,256))
    ii,jj=np.triu_indices(k,1);edges=np.zeros((256,len(ii)));idx=np.arange(k);G=np.zeros((256,k,k))
    log=[]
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
        if t%8==0 or t==190:
            contrast=np.linalg.norm(W[ii]-W[jj],axis=(2,3)).T
            E=edges*(mass[ii].T>1)*(mass[jj].T>1)
            control=(mass[ii].T>1)&(mass[jj].T>1)
            log.append([t,(edges>0).sum()/256,(edges>.001).sum()/256,(E*contrast).sum()/max(E.sum(),1e-12),contrast[control].mean() if control.any() else 0])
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
    return P,log
if __name__=='__main__':
 seed=1;d=np.load('mixed1.npz');c=np.load('cache1.npz')
 p,log=run(d['z'],c['F'],c['now'],seed,modes=['history'])
 np.savetxt('edges.csv',log,delimiter=',',header='tick,positive,above_001,weighted_distance,all_distance',comments='')
 print(log[-1])
 if __import__('os').path.exists('pred1.npz'):assert np.allclose(p['history'],np.load('pred1.npz')['history'])
