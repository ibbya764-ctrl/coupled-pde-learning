from experiment import *
def squares(J):
    x,y=J
    r=np.where((x>=0)&(y>=0)&(y[x]>=0)&(y[x]==x[y]))[0]
    return r,x[r],y[r]
def products(F,S):
    r,i,j=S
    return F[0,r]@F[1,i],F[1,r]@F[0,j]
def estimate(J,W,hide,S,mode,seed):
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
        return G[r,None,None]*diffuse(known)[r],G[r[~known]].mean(),~known
    if mode=='validated':
        folds=rng.integers(4,size=len(r));pred=obs*0
        for k in range(4):
            idx=r[known&(folds==k)]
            pred[idx]=diffuse(known&(folds!=k))[idx]
        g=np.clip(np.sum(pred*obs)/(np.sum(pred**2)+1e-12),0,1)
    return g*diffuse(known)[r],g,~known
def solve(J,W,hide,S,H,mode,rate=.08,n=160):
    r,i,j=S;F=W.copy();D=np.zeros_like(H);P=np.eye(2)+H
    for _ in range(n):
        a,b,c,d=F[0,r],F[1,i],F[1,r],F[0,j]
        R=a@b-P@c@d-D
        if mode=='absorb':D+=rate*R
        Z=T(P)@R
        G=np.zeros_like(F)
        G[0,r]+=R@T(b);G[1,i]+=T(a)@R
        G[1,r]-=Z@T(d);G[0,j]-=T(c)@Z
        F[hide]-=rate*G[hide]
    u,v=products(F,S)
    return F,u-P@v-D
def run(seed):
    r=np.random.default_rng(2060000+seed)
    base=np.load(f'data{seed}.npz');m=np.load(f'model{seed}.npz')
    net=np.load(f'cache{seed}curved.npz');P=net['perm'];inv=P.argsort()
    hide=(r.random((2,256))<.15)[:,P]
    rows=[]
    for kind,k,d in [('rough',np.load(f'cache{seed}rough.npz'),np.load(f'rough{seed}.npz')),('rotation',net,base),('stretch',np.load(f'stretch{seed}.npz'),np.load(f'stretch{seed}.npz'))]:
        ix=k['ix'];M=d['M']
        assert np.array_equal(ix,net['ix'])
        truth=np.stack([M[h].reshape(256,2,2)[P[ix[h]]] for h in range(2)])
        # Evaluation only: express true matrices in the learned coordinates.
        A=np.linalg.lstsq(base['X'][:-1].reshape(-1,2),base['N'][:-1].reshape(-1,2),rcond=None)[0].T
        truth=A@truth@np.linalg.inv(A)
        I,W=observe(hide,ix,k['W'])
        J,C=growth(I)
        assert ((J<0)|(J==ix)).all()
        tests=[]
        rng=np.random.default_rng(211000+seed)
        for route in [[0]*4+[1]*4,[1]*4+[0]*4,[0,1]*4]:
            goal=path(M,base['X'][-1],route)
            _,_,A,B,U,V=sample(rng,1+goal[...,0],goal[...,1],0.)
            tests.append((route,A[1],B[1],np.stack([U,V])))
        def score(F,mode):
            scores=[]
            for route,A,B,target in tests:
                z=base['N'][-1].reshape(256,2)[P]
                for h in route:z=apply(F[h],z[J[h]])
                w=m['w']+((z[inv].reshape(16,16,2)+base['origin'])@m['B'])[:,:,None,:]
                scores.append(rel(np.stack(rollout(A,B,w)),target))
            ok=hide&(J>=0)
            U,V=products(truth,S)
            assert np.isfinite(F).all() and np.array_equal(F[~hide],W[~hide])
            rows.append([seed,kind,mode,np.mean(scores),rel(F[hide],truth[hide]),rel((H@V)[test],(U-V)[test]),np.mean(R[test]**2)**.5,g,test.sum()])
        S=squares(J)
        for mode in ['baseline','local','localhalf','localpositive']:
            H,g,test=estimate(J,W,hide,S,mode,seed)
            if mode in ['baseline','absorb']:H*=0;g=0
            F,R=solve(J,W,hide,S,H,mode,*((.04,320) if mode=='half' else (.08,160)))
            score(F,mode)
    return rows
if __name__=='__main__':save(run,'local','seed kind mode wave map loop_ratio internal gain count')
