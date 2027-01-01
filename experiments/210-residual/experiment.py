from continuous import *
from connection import T
def growth(I,n=32):
    # local moving-endpoint affinities. A proposed move predicts the observed source.
    L,_=adjacency(I,np.zeros((*I.shape,2,2)))
    miss=I<0
    hit=np.zeros((256,4,4));count=hit.copy()
    for j in I:
        for a,s in enumerate(L):
            for b,l in enumerate(L):
                t=l[j]
                ok=(s>=0)&(j>=0)&(t>=0)&(j[s]>=0)
                count[:,a,b]+=ok
                hit[:,a,b]+=ok&(j[s]==t)
    C=np.full_like(hit,.25)
    for _ in range(n):
        lap=sum((C[l]-C)*(l>=0)[:,None,None] for l in L)
        C+=.12*(lap+hit-count*C)
    J=I.copy()
    for _ in range(16):
        L,_=adjacency(J,np.zeros((*J.shape,2,2)))
        out=J.copy()
        for h,j in enumerate(J):
            for a,s in enumerate(L):
                b=C[:,a].argmax(1);t=L[b,j]
                valid=(s>=0)&(j>=0)&(t>=0)&(C[np.arange(256),a,b]>.55)
                assert ((out[h,s[valid]]<0)|(out[h,s[valid]]==t[valid])).all()
                out[h,s[valid]]=t[valid]
        if np.array_equal(J,out):break
        J=out
    return J,C
def evolve_maps(J,W,free,rate=.08,n=160,adaptive=False):
    # Forward paths meeting at a common receiver. Never use a reverse transform.
    x,y=J
    r=np.where((x>=0)&(y>=0)&(y[x]>=0)&(y[x]==x[y]))[0]
    i=x[r];j=y[r]
    F=W.copy()
    c=np.ones(len(r));history=[]
    for tick in range(n):
        a,b,d,e=F[0,r],F[1,i],F[1,r],F[0,j]
        R=a@b-d@e
        energy=(R**2).sum((1,2))
        history.append(energy.mean())
        if adaptive:
            c+=rate*(1-c-2*c*energy)
            c=np.clip(c,.1,1)
        R=R*c[:,None,None]
        grad=np.zeros_like(F)
        grad[0,r]+=R@T(b);grad[1,i]+=T(a)@R
        grad[1,r]-=R@T(e);grad[0,j]-=T(d)@R
        F[free]-=rate*grad[free]
    return F,np.array(history)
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
        old,prior,_,_=nonlinear(I,W)
        assert np.array_equal(old,J)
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
            def distortion(X):return np.linalg.norm(T(X)@X-np.eye(2),axis=(-1,-2)).mean()
            rows.append([seed,kind,mode,np.mean(scores),rel(F[hide],truth[hide]),distortion(F[ok]),distortion(truth[ok]),ok.sum()/hide.sum(),np.mean(np.linalg.norm(F[hide],axis=(-1,-2))>.05),np.mean(C.argmax(2)==np.arange(4))])
        score(W,'zero');score(prior,'prior')
        for mode,rate,n,ad in [('residual',.08,160,False),('adaptive',.08,160,True),('half',.04,320,False)]:
            F,H=evolve_maps(J,W,hide,rate,n,ad)
            assert np.isfinite(F).all()
            score(F,mode)
            if seed==1:np.save(f'{kind}_{mode}.npy',H)
        score(np.where((hide&(J>=0))[...,None,None],truth,W),'oracle')
    return rows
if __name__=='__main__':save(run,'experiment','seed kind mode wave matrix distortion true_distortion recovered active matched')
