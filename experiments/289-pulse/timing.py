from pulse import *
def returns(C,v):
    # exact spectral solution of leapfrog evaluated at nearest nominal lap time
    D=np.zeros((8,128,128))
    for i,c in enumerate(C):
        j=i%8;k=(i+1)%8
        D[i//8,16*j:16*j+16,16*k:16*k+16]=c
    D=D+T(D)
    lam,U=np.linalg.eigh(D)
    assert abs(lam).max()<=2+1e-10
    t=round(8/v)
    freq=np.arccos(np.clip(1-v*v+v*v*lam/2,-1,1))
    A=(U*np.cos(t*freq)[:,None,:])@T(U)
    return np.stack([A[i//8,i%8*16:i%8*16+16,i%8*16:i%8*16+16] for i in range(64)])
if __name__=='__main__':
    with open('timing.csv','w') as f:
        wr=csv.writer(f);wr.writerow('seed kind speed time error signed invariant same reflected'.split())
        for s in range(1102,1113):
            for kind in [0,1]:
                w=np.load(f'W_{s}_{kind}_8.npy')
                X,Y,R=data(s,kind)
                C=react(react(edges(w)))
                for v in [1.,.95,8/9,.8,.5]:
                    H=returns(C,v)
                    if v==1:assert np.allclose(H,propagate(C,'wave',8)[8],atol=1e-10)
                    wr.writerow([s,kind,v,round(8/v),*metrics(H@(w@T(w)),X,Y,R,kind==1)])
