from field import *
def nonlinear(I,W,n=48,dt=.6,history=False):
    # Exact sparse representation for partial permutations. Abort on collisions.
    L,U=adjacency(I,W);C=coefficients(I,L)
    K=(I>=0).astype(float);F=W.copy()
    J=I.copy();free=I<0;log=[]
    for k in range(n):
        L,U=adjacency(J,F)
        mass=np.zeros((4,256));mass[:2]=K
        for a in range(2):
            known=J[a]>=0
            mass[a+2,J[a,known]]=K[a,known]
        M=K.copy();G=F.copy();idx=J.copy()
        for h in range(2):
            r=np.where(J[h]>=0)[0];c=J[h,r]
            for a,b in zip(*np.nonzero(C)):
                s=L[a,r];t=L[b,c]
                take=(s>=0)&(t>=0)
                p=r[take];q=c[take];s=s[take];t=t[take]
                assert ((idx[h,s]<0)|(idx[h,s]==t)).all()
                idx[h,s]=t
                scale=dt*C[a,b];alpha=scale*mass[a,p]*mass[b,q]
                M[h,p]-=alpha*K[h,p];M[h,s]+=alpha*K[h,p]
                G[h,p]-=alpha[:,None,None]*F[h,p]
                G[h,s]+=scale*(U[a,p].transpose(0,2,1)@F[h,p]@U[b,q])
        G+=dt*.8*(K[...,None,None]**2*F-F@F.swapaxes(-1,-2)@F)
        J[free]=idx[free];F[free]=G[free];K[free]=M[free]
        assert np.max(K)<=1+1e-9 and K.min()>=0
        if history:log.append(K.copy())
    return J,F,K,np.array(log)
def trial(seed):
    out=[]
    for r,kind,label,ix,M,hide,score in data_for(seed):
        I,W=observe(hide,ix,M)
        r.random((12,2,256))
        J,F,K,log=nonlinear(I,W,history=seed==1 and kind=='curved')
        if len(log):np.savez('progress_'+label+'.npz',log=log,ix=ix,J=J,hidden=hide)
        if seed==1 and kind=='curved':
            j,f,k,_=nonlinear(I,W,96,.3)
            assert np.array_equal(j,J)
            print(label,'halved dt error',score(j,f)[0],score(J,F)[0])
        out.append([seed,kind,label,'continuous',*score(J,F),K[hide].mean(),np.mean(K[hide]>.05)])
    return out
if __name__=='__main__':save(trial,'continuous','seed kind label mode error recovered wrong matrix strength above')
