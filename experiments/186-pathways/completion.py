from pathway import *
def recover(u,v,mask,W):
    # Negative gradient flow of half the squared discrepancy, with observations clamped.
    a=u.copy();b=v.copy()
    for _ in range(12):
        e=b-a@W
        a=a+.16*(e@W.T)
        b=b-.16*e
        a[mask]=u[mask];b[~mask]=v[~mask]
    return a,b
def run(seed):
    data,x,y,T,perm,inv=setup(seed)
    r=np.random.default_rng(1910000+seed)
    m=np.load('model%d.npz'%seed)
    both=r.random(256)<.5
    co=np.eye(2)[r.integers(2,size=256)].T.copy()
    co[:,both]=1/np.sqrt(2)
    targets=(y*co[None,:,:,None]).sum(1)
    goals=np.stack([step(data['M'],data['X'][-1],d).reshape(256,2)[perm] for d in [0,1]])
    target=(goals*co[...,None]).sum(0)[inv].reshape(16,16,2)
    def encode(t):
        x,y,*_=sample(r,1+t[...,0],t[...,1],.003)
        return (infer(x,y,m['w'],m['B'],8).mean(2)-data['origin']).reshape(256,2)[perm].ravel()
    a=x[-1].ravel();b=encode(target)
    def scene(t):
        _,_,A,H,U,V=sample(r,1+t[...,0],t[...,1],0.)
        def loss(q):
            z=q.reshape(256,2)[inv].reshape(16,16,2)+data['origin']
            u,v=rollout(A[1],H[1],m['w']+(z@m['B'])[:,:,None,:])
            return rel(np.stack([u,v]),np.stack([U,V]))
        return loss
    source=scene(data['X'][-1]);dest=scene(target)
    # In each layer exactly half the sites are visible, complementary masks.
    mask=np.repeat(r.permutation(256)<128,2)
    u=a*mask;v=b*(~mask)
    rows=[]
    def score(name,p,q):
        rows.append([seed,name,source(p),dest(q),rel(p[~mask],a[~mask]),rel(q[mask],b[mask])])
    score('blank',u,v);score('observed',a,b)
    for mode in ['independent','feedback','replay']:
        W=fit(x[:-1],targets,mode)
        score(mode,*recover(u,v,mask,W))
        score(mode+'_forward',u,np.where(mask,u@W,v))
        if mode=='replay':
            score('miswired',*recover(u,v,mask,W[r.permutation(512)]))
            if seed==1:np.savez('conductance.npz',W=W,mask=mask,a=a,b=b)
    return rows
if __name__=='__main__':save(run,'completion','seed mode source destination hidden_source hidden_destination')
