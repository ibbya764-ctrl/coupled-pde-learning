from links import *
def adjacency(I,W):
    rev=np.full_like(I,-1);back=np.zeros_like(W)
    for j in range(2):
        ok=I[j]>=0
        rev[j,I[j,ok]]=np.where(ok)[0]
        back[j,I[j,ok]]=W[j,ok].transpose(0,2,1)
    return np.concatenate([I,rev]),np.concatenate([W,back])
def coefficients(I,L):
    # Unit coactivation-amplitude trace on the visible support of the product field.
    C=np.zeros((4,4))
    for i in I:
        u=np.flatnonzero(i>=0); v=i[u]
        for a in range(4):
            for b in range(4):
                s,t=L[a,u],L[b,v]
                C[a,b]+=np.sum((s>=0)&(t>=0)&(i[s]==t))
    return C/C.sum() if C.sum() else C
def evolve(I,W,mode='learn',steps=32,dt=.8):
    L,U=adjacency(I,W);C=coefficients(I,L)
    if mode=='equal':C[:]=1/16
    if mode=='fixed':C=np.eye(4)/4
    if mode=='off':C[:]=0
    if mode=='wrong':C=C[:,[1,0,3,2]]
    J=I.copy();V=W.copy()
    for h in range(2):
        miss=np.where(I[h]<0)[0];seen=np.where(I[h]>=0)[0]
        if not len(miss):continue
        # State components: activity and four entries of transported coefficient mass.
        K=np.zeros((256,256));F=np.zeros((256,256,2,2))
        K[seen,I[h,seen]]=1;F[seen,I[h,seen]]=W[h,seen]
        ix=np.nonzero(C)
        # Accumulate flux from active neighbours only. Symmetric C with reverse moves.
        for tick in range(steps):
            r,c=np.nonzero(K)
            X=F[r,c]
            dk=np.zeros_like(K);df=np.zeros_like(F)
            for a,b in zip(*ix):
                i=L[a,r];j=L[b,c]
                valid=(i>=0)&(j>=0)
                i=i[valid];j=j[valid];p=r[valid];q=c[valid]
                alpha=C[a,b]*dt
                # outgoing and incoming terms on the product graph
                dk[p,q]-=alpha*K[p,q];dk[i,j]+=alpha*K[p,q]
                df[p,q]-=alpha*X[valid]
                df[i,j]+=alpha*(U[a,p].transpose(0,2,1)@X[valid]@U[b,q])
            K[miss]+=dk[miss];F[miss]+=df[miss]
        peak=K[miss].argmax(1);mass=K[miss,peak]
        ok=mass>.05
        J[h,miss[ok]]=peak[ok]
        V[h,miss[ok]]=F[miss[ok],peak[ok]]/mass[ok,None,None]
    return J,V,C
def observe(mask,ix,M):return np.where(mask,-1,ix),np.where(mask[...,None,None],0.,M)
def data_for(seed):
    r=np.random.default_rng(2060000+seed)
    data=np.load('data%d.npz'%seed);m=np.load('model%d.npz'%seed)
    masks=[r.random((2,16,16))<.15,np.zeros((2,16,16),bool)]
    masks[1][:,:6,:6]=True
    masks[1]=np.roll(masks[1],tuple(r.integers(16,size=2)),(1,2))
    for kind in ['flat','curved','rough']:
        d=data if kind=='curved' else np.load(kind+'%d.npz'%seed)
        net=np.load('cache%d%s.npz'%(seed,kind));ix,M,P=net['ix'],net['W'],net['perm']
        inv=np.argsort(P);Z=data['N'][-1].reshape(256,2)[P]
        tests=[]
        for route in [[0]*4+[1]*4,[1]*4+[0]*4,[0,1]*4]:
            goal=path(d['M'],data['X'][-1],route)
            _,_,A,B,U,V=sample(r,1+goal[...,0],goal[...,1],0.)
            tests.append((route,A[1],B[1],np.stack([U,V])))
        for label,mask in zip(['scatter','block'],masks):
            hide=mask.reshape(2,256)[:,P]
            def score(J,F):
                scores=[]
                for route,A,B,target in tests:
                    z=Z.copy()
                    for a in route:z=apply(F[a],z[J[a]])
                    w=m['w']+((z[inv].reshape(16,16,2)+data['origin'])@m['B'])[:,:,None,:]
                    u,v=rollout(A,B,w)
                    scores.append(rel(np.stack([u,v]),target))
                return [np.mean(scores),((J==ix)&hide).sum()/hide.sum(),((J>=0)&(J!=ix)).sum(),rel(F[hide],M[hide])]
            yield r,kind,label,ix,M,hide,score
def feedback(I,W,n=4,steps=8,dt=.8):
    for _ in range(n):
        j,f,C=evolve(I,W,'learn',steps,dt)
        if np.array_equal(j,I):break
        I,W=j,f
    return j,f,C
def run(seed):
    rows=[]
    for r,kind,label,ix,M,hide,score in data_for(seed):
        I,W=observe(hide,ix,M)
        r.random((12,2,256))
        for mode in ['learn','fixed','off','feedback']:
            if mode=='off':J,F,C=I,W,np.zeros((4,4))
            elif mode=='feedback':J,F,C=feedback(I,W)
            else:J,F,C=evolve(I,W,mode)
            rows.append([seed,kind,label,mode,*score(J,F),np.trace(C)])
    return rows
head='seed kind label mode error recovered wrong matrix diagonal'
if __name__=='__main__':save(run,'field',head)
