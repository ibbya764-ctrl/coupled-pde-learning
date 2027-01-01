from grow import *
def estimate(X,Y,center,B,kind):
    V=X@B;t=Y-X@center
    H=np.einsum('ntxyi,ntxyj->nxyij',V,V);p=(V*t[...,None]).sum(1)
    if kind!='point':
        for _ in range(3):
            H=.4*H+.15*sum(np.roll(H,s,i) for s in [-1,1] for i in [1,2])
            p=.4*p+.15*sum(np.roll(p,s,i) for s in [-1,1] for i in [1,2])
    z=np.zeros_like(p);v=0
    if kind=='scaled':
        scale=np.sqrt(.001+H.diagonal(axis1=-2,axis2=-1))
        p=p/scale;H=H/(scale[...,None]*scale[...,None,:])
    else:scale=1
    eta=1.1/(.001+np.trace(H,axis1=-2,axis2=-1)[...,None])
    for _ in range(24):
        v=.68*v+eta*(p-np.einsum('nxyij,nxyj->nxyi',H,z)-.0003*z)
        z+=v
    z=z/scale
    z/=np.maximum(1,np.linalg.norm(z,axis=-1,keepdims=True)/.36)
    return center+z@B.T
def run(seed):
    np.linalg.solve=block_solve
    rng=np.random.default_rng(5110000+seed);tr,P=geometry(rng);Q=projector(((tr//8)//2)*4+(tr%8)//2)
    f,_=movie(rng,P,Q,0,0,n=12);R,T=prepare(f,evolve)
    def fit(f):return fit_field(f,R,T).mean((0,1))
    a=fit(f);b=fit(movie(rng,P,Q,1,0,n=12)[0])
    center=(a+b)/2;B=direction(a-b)[:,None];bases=[B];records=[]
    seq=[('familiar',(.3,0,0,0)),('axial',(.45,1,0,0)),('noise1',(.5,0,0,0)),('diagonal',(.45,0,1,0)),('repeat',(.6,.4,-.6,0)),('damping',(.45,0,0,1)),('noise2',(.57,0,0,0)),('combined',(.45,.5,-.5,.7))]
    for name,params in seq:
        noise=.024 if 'noise' in name else .006
        train,_=movie(rng,P,Q,*params,n=6,noise=noise)
        val,_=movie(rng,P,Q,*params,n=4,noise=noise)
        w=fit(train);old=center+B@(B.T@(w-center))
        X,Y=examples(val,R,T)
        gain=1-((Y-X@w)**2).sum()/((Y-X@old)**2).sum()
        if gain>.10:B=np.column_stack([B,direction(w-old)])
        if name in ['axial','diagonal','damping']:bases.append(B)
        assert np.allclose(B.T@B,np.eye(B.shape[1]))
    x,y=np.indices((16,16));u=np.sin(x*np.pi/8);v=np.cos(y*np.pi/8)
    z=np.sin((x+y)*np.pi/8)
    cases={'original':(.5+.38*u,0,0,0),'early':(.5+.26*u,.8*v,0,0),'second':(.5+.26*u,.7*v,.7*z,0),'all':(.5+.26*u,.7*v,.7*z,.45+.4*np.cos((x-y)*np.pi/8)),'uniform':(.37,-.6,.55,.8)}
    for name,p in cases.items():
        f,truth=movie(rng,P,Q,*p)
        X,Y=examples(f[:,:4],R,T)
        for method,W in [('old',adapt(X,Y,center,B))]+[(kind,estimate(X,Y,center,B,kind)) for kind in ['point','pooled','scaled']]:
            records.append([seed,name,method,err(predict(f[:,:4],R,T,W),truth[:,15]),B.shape[1]])
        loss=[];proposals=[]
        for basis in bases:
            temp=estimate(X[:,:1],Y[:,:1],center,basis,'scaled')
            loss.append(((Y[:,1]-(X[:,1]*temp).sum(-1))**2).mean((1,2)))
            proposals.append(estimate(X,Y,center,basis,'scaled'))
        i=np.argmin(loss,axis=0)
        W=np.stack(proposals)[i,np.arange(len(i))]
        records.append([seed,name,'choose',err(predict(f[:,:4],R,T,W),truth[:,15]),i.mean()+1])
    return records
if __name__=='__main__':write('metric','seed case method value size',run)
