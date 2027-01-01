from local import *
from connection import step
def run(seed):
    r=np.random.default_rng(2060000+seed)
    base=np.load(f'data{seed}.npz');m=np.load(f'model{seed}.npz')
    net=np.load(f'cache{seed}curved.npz');P=net['perm'];inv=P.argsort()
    hide=(r.random((2,256))<.15)[:,P]
    tag=(np.arange(16)[:,None]-seed)%16
    rough=np.load(f'rough{seed}.npz')
    M=np.where((tag>=8)[None,:,:,None,None],rough['M'],base['M'])
    # Build cached rows directly from the corresponding independent encoder observations.
    # The two caches have identical source indices, and their fits are per row.
    ix=net['ix'];assert np.array_equal(ix,np.load(f'cache{seed}rough.npz')['ix'])
    t=np.broadcast_to(tag,(16,16)).ravel()[P]
    W=np.where((t[ix]>=8)[...,None,None],np.load(f'cache{seed}rough.npz')['W'],net['W'])
    I,W=observe(hide,ix,W);J,C=growth(I)
    S=squares(J);rows=[]
    tests=[]
    rng=np.random.default_rng(211000+seed)
    for route in [[0]*4+[1]*4,[1]*4+[0]*4,[0,1]*4]:
        goal=path(M,base['X'][-1],route)
        _,_,A,B,U,V=sample(rng,1+goal[...,0],goal[...,1],0.)
        tests.append((route,A[1],B[1],np.stack([U,V])))
    for mode in ['baseline','diffuse','validated','local','permuted']:
        if mode in ['local','permuted']:
            H,g,test=profile(J,W,hide,S,'local',seed)
            if mode=='permuted':g=np.random.default_rng(seed+1700).permutation(g)
        else:
            H,a,test=estimate(J,W,hide,S,mode,seed)
            g=np.full(len(H),0 if mode=='baseline' else a)
        F,R=solve(J,W,hide,S,H*g[:,None,None],mode)
        scores=[]
        for route,A,B,target in tests:
            z=base['N'][-1].reshape(256,2)[P]
            for h in route:z=apply(F[h],z[J[h]])
            w=m['w']+((z[inv].reshape(16,16,2)+base['origin'])@m['B'])[:,:,None,:]
            scores.append(rel(np.stack(rollout(A,B,w)),target))
        region=t[S[0]]
        if mode=="local":np.savez(f"profile{seed}.npz",region=region,gain=g,test=test)
        rows.append([seed,mode,np.mean(scores),g[test&(region>=2)&(region<=7)].mean(),g[test&(region>=10)&(region<=15)].mean()])
    return rows
def profile(J,W,hide,S,mode,seed):
    r,i,j=S
    known=~(hide[0,r]|hide[1,i]|hide[1,r]|hide[0,j])
    u,v=products(W,S)
    obs=np.zeros((256,2,2))
    obs[r[known]]=(u[known]-v[known])@np.linalg.inv(v[known])
    rng=np.random.default_rng(seed+883)
    if mode=='shuffle':obs[r[known]]=rng.permutation(obs[r[known]])
    h,p=np.where(~hide);q=J[h,p]
    L=W[h,p];B=np.linalg.inv(L)
    if mode=='plain':L=B=np.broadcast_to(np.eye(2),L.shape)
    def diffuse(mask):
        H=np.zeros_like(obs)
        for _ in range(40):
            lap=np.zeros_like(H)
            np.add.at(lap,p,L@H[q]@B-H[p])
            np.add.at(lap,q,B@H[p]@L-H[q])
            H+=.15*lap
            H[r[mask]]+=.3*(obs[r[mask]]-H[r[mask]])
        return H
    g=1.
    if mode.startswith('local'):
        # A single spatial step from the observed loops, excluding each centre.
        Z=np.zeros_like(obs)
        np.add.at(Z,p,L@obs[q]@B)
        np.add.at(Z,q,B@obs[p]@L)
        knownsites=np.zeros(256,bool);knownsites[r[known]]=True
        Z/=np.maximum(1,np.bincount(p,knownsites[q],256)+np.bincount(q,knownsites[p],256))[:,None,None]
        G=np.zeros(256)
        source=(Z*obs).sum((1,2))
        power=(Z*Z).sum((1,2))*knownsites
        dt=.13 if mode!='localhalf' else .065
        for _ in range(80 if mode!='localhalf' else 160):
            flow=G[q]-G[p]
            lap=np.bincount(p,flow,256)-np.bincount(q,flow,256)
            G+=dt*(lap+(source-G*power)/(.01+power))
            G=np.clip(G,-1 if mode!='localpositive' else 0,1)
        return diffuse(known)[r],G[r],~known
if __name__=='__main__':save(run,'mixed','seed mode wave smooth_gain rough_gain')
