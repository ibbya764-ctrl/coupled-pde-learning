from recall import *
def movie(rng,P,Q,k,l,n=8,noise=.006):
    x,y=waves(int(rng.integers(2**30)),.15,n,1,(1,6),2)[0].transpose(1,0,2,3)
    h=g=x;arr=[x,y]
    for _ in range(22):
        h=.65*h+.35*y;g=.85*g+.15*h
        def diff(a,b):return sum(np.roll(y,(s*a,s*b),(-2,-1)) for s in [-1,1])-2*y
        dx,dy=diff(0,1),diff(1,0)
        a=.21*dx+.14*dy;b=.21*diff(1,1)+.14*diff(1,-1)
        x,y=y,y+.87*(y-x)+(1-k)*a+k*b+.065*l*(dx-dy)+.16*(pool(h,P)-y)+.105*(pool(g,Q)-y)
        arr.append(y)
    u=np.stack(arr,1)
    return u+rng.normal(0,noise,u.shape),u
def adapt(X,Y,center,B,steps=24):
    V=X@B
    z=np.zeros_like(V[:,0]);target=Y-X@center
    den=.001+(V*V).sum((1,4))[...,None]
    for _ in range(steps):
        residual=target-(V*z[:,None]).sum(-1)
        z+=.9*(V*residual[...,None]).sum(1)/den
        z/=np.maximum(1,np.linalg.norm(z,axis=-1,keepdims=True)/.36)
        flux=0
        for j in [1,2]:
            h=np.roll(z,-1,j)-z
            q=h/(1+((h*h).sum(-1,keepdims=True)/.026)**2)
            flux+=q-np.roll(q,1,j)
        z+=.18*flux
    return center+z@B.T
def direction(v):return v/np.linalg.norm(v)
def learn(seed):
    np.linalg.solve=block_solve
    rng=np.random.default_rng(4310000+seed);tr,P=geometry(rng);Q=projector(((tr//8)//2)*4+(tr%8)//2)
    f,_=movie(rng,P,Q,0,0,12);R,T=prepare(f,evolve)
    def get(f):return fit_field(f,R,T).mean((0,1))
    a=get(f);b=get(movie(rng,P,Q,1,0,12)[0])
    center=(a+b)/2;axis=direction(a-b);B=axis[:,None];rows=[]
    for name,k,l,noise in [('old',.28,0,.006),('noise',.61,0,.024),('novel',.43,1,.006),('weak',.43,.12,.006)]:
        train,_=movie(rng,P,Q,k,l,6,noise);val,_=movie(rng,P,Q,k,l,4,noise)
        w=get(train);old=center+axis*((w-center)@axis)
        X,Y=examples(val,R,T)
        gain=1-((Y-X@w)**2).sum()/((Y-X@old)**2).sum()
        rows.append([seed,name,'gate',gain,int(gain>.10)])
        if name=='novel':U=np.column_stack([axis,direction(w-old)]);G=U if gain>.1 else B
    x,y=np.indices((16,16));r=rng.normal(size=12);random=np.column_stack([axis,direction(r-axis*(r@axis))])
    for case,k,l in [('return',.5+.44*np.cos(x*np.pi/8),0),('smooth',.5+.38*np.cos(x*np.pi/8),.88*np.sin(y*np.pi/8)),('split',.2+.6*(x<8),np.where(y<8,.8,-.8)),('patch',rng.uniform(.1,.9,64)[tr].reshape(16,16),rng.uniform(-1,1,64)[tr].reshape(16,16))]:
        v,u=movie(rng,P,Q,k,l);X,Y=examples(v[:,:4],R,T)
        for method,basis in [('one',B),('expanded',G),('random',random),('all',np.eye(12))]:
            W=adapt(X,Y,center,basis)
            rows.append([seed,case,method,err(predict(v[:,:4],R,T,W),u[:,15]),basis.shape[1]])
    return rows
if __name__=='__main__':write('expand','seed case method value size',learn)
