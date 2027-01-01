from expand import *
def movie(rng,P,Q,k,l,m=0,d=0,n=8,noise=.006):
    x,y=waves(int(rng.integers(2**30)),.15,n,1,(1,6),2)[0].transpose(1,0,2,3)
    h=g=x;arr=[x,y]
    for _ in range(22):
        h=.65*h+.35*y;g=.85*g+.15*h
        def diff(a,b):return sum(np.roll(y,(s*a,s*b),(-2,-1)) for s in [-1,1])-2*y
        dx,dy=diff(0,1),diff(1,0)
        a=.21*dx+.14*dy;b=.21*diff(1,1)+.14*diff(1,-1)
        x,y=y,y+(.87-.09*d)*(y-x)+.065*m*(diff(1,1)-diff(1,-1))+(1-k)*a+k*b+.065*l*(dx-dy)+.16*(pool(h,P)-y)+.105*(pool(g,Q)-y)
        arr.append(y)
    u=np.stack(arr,1)
    return u+rng.normal(0,noise,u.shape),u
def run(seed):
    np.linalg.solve=block_solve
    rng=np.random.default_rng(5050000+seed);tr,P=geometry(rng);Q=projector(((tr//8)//2)*4+(tr%8)//2)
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
        records.append([seed,name,'gain',gain,B.shape[1]])
    x,y=np.indices((16,16));u=np.sin(x*np.pi/8);v=np.cos(y*np.pi/8)
    z=np.sin((x+y)*np.pi/8)
    cases={'original':(.5+.38*u,0,0,0),'early':(.5+.26*u,.8*v,0,0),'second':(.5+.26*u,.7*v,.7*z,0),'all':(.5+.26*u,.7*v,.7*z,.45+.4*np.cos((x-y)*np.pi/8)),'uniform':(.37,-.6,.55,.8)}
    for name,p in cases.items():
        f,truth=movie(rng,P,Q,*p)
        X,Y=examples(f[:,:4],R,T)
        for i,basis in enumerate(bases+[B]):
            W=adapt(X,Y,center,basis)
            records.append([seed,name,'stage'+str(i),err(predict(f[:,:4],R,T,W),truth[:,15]),basis.shape[1]])
    return records
if __name__=='__main__':write('growth','seed case method value size',run)
