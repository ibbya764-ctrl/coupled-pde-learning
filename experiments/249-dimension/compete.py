from dimension import *
def compete(x,y,seed,shrink=.06):
    rng=np.random.default_rng(250000+seed)
    A=rng.normal(0,.03,(1,16,K)).repeat(256,0)
    B=rng.normal(0,.03,(1,K,16)).repeat(256,0)
    S=x.transpose(0,2,1)@x/x.shape[1];R=x.transpose(0,2,1)@y/y.shape[1]
    for t in range(240):
        E=R-S@(A@B)
        dA=E@B.transpose(0,2,1)-.1*A
        dB=A.transpose(0,2,1)@E-.1*B
        A+=.17*dA+.06*lap(A[None])[0]
        B+=.17*dB+.06*lap(B[None])[0]
        if t>=40:
            power=(A**2).sum(1)+(B**2).sum(2)
            f=np.maximum(0,1-.17*shrink/(.01+power))
            A*=f[:,None,:];B*=f[:,:,None]
    return A,B
def test(seed,alpha):
    label,(x,y,_,_),(X,Y,Z,W)=world(seed)
    A,B=compete(x,y,seed,alpha)
    power=(A**2).sum(1)+(B**2).sum(2)
    n=(power>1.e-6).sum(1);r=rank(np.linalg.svd(A,compute_uv=False))
    return [[seed,alpha,names[j],target[j],np.mean(n[i]==target[j]),np.median(n[i]),np.mean(r[i]==target[j]),err(X[i]@A[i]@B[i],W[i])] for j in range(6) for i in [label==j]]
if __name__=='__main__':
 for alpha in [.08,.16,.25]:
    print(alpha,np.round(np.array([r[4:] for r in test(1,alpha)]),3))
