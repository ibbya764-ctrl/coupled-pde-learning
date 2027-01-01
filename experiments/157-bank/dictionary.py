from experiment import *
def test(seed):
    r=np.random.default_rng(170000+seed)
    j=(np.arange(16)+r.integers(16))%16
    A=np.where(j<8,.65,1.35);B=2-A
    m=Expand()
    for c,n in [(A,280),(B,80),(A,80),(B,80)]:
        X,Y,*_=data(r,c,n)
        for x,y in zip(X,Y):m.step(x,y)
    assert len(m.bank)==2
    flat=m.weights.reshape(-1,12)
    _,_,vh=np.linalg.svd(flat-flat.mean(0),full_matrices=False)
    proj=flat@vh[0]
    centers=flat[[proj.argmin(),proj.argmax()]]
    for _ in range(10):
        idx=((flat[:,None]-centers)**2).sum(-1).argmin(1)
        centers=np.stack([flat[idx==k].mean(0) for k in range(2)])
    del flat,m,idx
    r=np.random.default_rng(490000+seed)
    rows=[]
    for h,c in enumerate([r.permutation(A),r.uniform(.65,1.35,16),r.choice([.45,1.55],16)]):
        X,Y,a,b,U,V=data(r,c,24)
        x=X.transpose(0,2,1,3,4).reshape(24,16,32,12)
        y=Y.transpose(0,2,1,3).reshape(24,16,32)
        d=x@(centers[1]-centers[0])
        t=(d*(y-x@centers[0])).sum(-1)/((d*d).sum(-1)+1e-8)
        for name in ['free','bounded','hard','ridge','ridge1','ridge01']:
            if name.startswith('ridge'):
                xt=x.swapaxes(-1,-2)
                reg={'ridge':.01,'ridge1':1.,'ridge01':.1}[name]
                w=np.linalg.solve(xt@x+reg*np.eye(12),xt@y[...,None])[...,0]
            else:
                q={'free':t,'bounded':np.clip(t,0,1),'hard':(t>.5)}[name]
                w=centers[0]+q[...,None]*(centers[1]-centers[0])
            z=loss(a,b,w[:,:,None,:],U,V)
            for i,value in enumerate(z):rows.append([seed,name,h,i,value])
    return rows
if __name__=='__main__':save(test,'dictionary','seed method block i error',range(1,25))
