from volume import *
def refine(w,e,d,X,Y,Z):
    # Further local corrections using imagined compositions
    h=features(e[None],d)[0]
    a,b,c=[features(v,d).reshape(-1,4,4,len(w)) for v in [X,Y,Z]]
    v=np.broadcast_to(w,(4,4,len(w))).copy()
    for i in range(800):
        x,y,z=a[i%len(a)],b[i%len(a)],c[i%len(a)]
        l,m,t=[(v*u).sum(-1,keepdims=True) for u in [x,y,z]]
        g=z-l*y-m*x
        v=diffuse(v-.68*(t-l*m)*g/(.001+(g*g).sum(-1,keepdims=True)))
        v+=((1-v@h)/(h@h))[...,None]*h
    return v.mean((0,1))
def decode(w,d,Q):
    # Compute physical polynomial coefficients by changing basis in each tensor slot.
    idx,s=basis(len(Q),d)
    import itertools
    T=np.zeros([len(Q)]*d)
    for ids,val in zip(idx,w/s):
        for p in itertools.permutations(ids):T[p]=val
    for i in range(d):
        T=np.moveaxis(np.tensordot(Q,T,axes=(1,i)),0,i)
    return T[tuple(idx.T)]*s*s
def test(seed):
    n=2+seed%2;r,sample,enc,W,e,x,f,Q=setup_n(9450000+seed,n)
    idx=np.argsort(f[:6144])[::-1][:1536];r.shuffle(idx)
    rank=np.argsort(f[6144:])
    U,V=enc(sample(512)),enc(sample(512));Z=compose(W,U,V)
    opts=[]
    for d in [1,2,3]:
        w=field(r,x[idx],d)
        w=w/(features(e[None],d)@w)[0]
        y=features(x[6144:],d)@w
        loss=(y[rank[-384:]]**2).mean()/(y[rank[:384]]**2).mean()
        a,b,c=[features(t,d)@w for t in (U,V,Z)]
        ops=[a+b,a-b,b-a,a*b,(a+b)/2,a,b]
        losses=[norm(c-v)/norm(c) for v in ops]
        opts.append((loss,min(losses),d,int(np.argmin(losses)),w))
    old=min(opts,key=lambda z:z[0]);pick=min(opts,key=lambda z:z[0]+z[1])
    _,_,d,pattern,w=pick
    A,B=[enc(sample(4096)) for i in range(2)]
    updated=refine(w,e,d,A,B,compose(W,A,B)) if pattern==3 else w
    mats=sample(2048);other=sample(2048)
    # Fresh tetrahedra or triangles, non-normalized transformations, flattened and near-flat cases.
    vertices=r.normal(size=(2048,n+1,n))
    edges=vertices[:,1:]-vertices[:,:1]
    full=r.normal(size=mats.shape)
    thin=mats.copy();thin[:,-1,:]=thin[:,0,:]+.01*thin[:,-1,:]
    rows=[];coeff=[]
    for name,deg,theta in [('failure',old[2],old[4]),('joint',d,w),('practised',d,updated)]:
        def score(M):return features(enc(M),deg)@theta
        y=score(mats);z=score(other@mats)
        physical=decode(theta,deg,Q)
        assert np.allclose(features(mats.reshape(len(mats),-1),deg)@(physical/basis(n*n,deg)[1]),y)
        coeff.append([seed,n,name,deg,*physical])
        for case,M in [('normal',mats),('unscaled',full),('thin',thin)]:
            truth=np.linalg.det(M);v=score(M)
            transformed=edges@M.transpose(0,2,1)
            truevolume=abs(np.linalg.det(transformed))/factorial(n)
            predvolume=abs(np.linalg.det(edges)*v)/factorial(n)
            rows.append([seed,n,name,case,deg,pattern,norm(v-truth)/norm(truth),np.mean(v*truth>0),norm(predvolume-truevolume)/norm(truevolume),norm(z-y*score(other))/norm(z)])
    return rows,coeff
if __name__=='__main__':
    with Pool(4) as pool:res=pool.map(test,range(64))
    for j,name in enumerate(['transfer','coeff']):
        with open(name+'.csv','w') as f:
            w=csv.writer(f)
            if j==0:w.writerow('seed n method case degree pattern relative orientation volume composition'.split())
            for a in res:w.writerows(a[j])
