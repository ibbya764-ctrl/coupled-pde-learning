from combine import *
def adapt(X,Y,start,axis):
    W=np.broadcast_to(start,X.shape[:1]+X.shape[2:]).copy()
    G=X if axis is None else (X@axis)[...,None]*axis
    for _ in range(10):
        e=Y-(X*W[:,None]).sum(-1)
        W+=.7*(G*e[...,None]).sum(1)/(.001+(G*G).sum((1,4))[...,None])
        h=W-start
        W=start+h/np.maximum(1,np.linalg.norm(h,axis=-1,keepdims=True)/.35)
        d=0
        for j in (1,2):
            jump=np.roll(W,-1,j)-W
            flux=jump/(1+((jump**2).sum(-1,keepdims=True)/.026)**2)
            d+=flux-np.roll(flux,1,j)
        W+=.12*d
    return W
def test(seed):
    np.linalg.solve=block_solve
    rng=np.random.default_rng(3730000+seed);tr,P=geometry(rng);Q=projector(((tr//8)//2)*4+(tr%8)//2)
    f,_=world(rng,P,Q,12,0);R,T=prepare(f,evolve)
    laws=[]
    for data in [f,world(rng,P,Q,12,1)[0]]:
        X,Y=examples(data,R,T)
        laws.append(plastic(X,Y,2,mu=.06,w=plastic(X,Y,12)).mean((0,1)))
    mean=np.mean(laws,0);axis=laws[1]-laws[0];axis/=np.linalg.norm(axis)
    random=rng.normal(size=12);random/=np.linalg.norm(random)
    y,x=np.indices((16,16));rows=[]
    for case,k in [('half',1.*(x<8)),('irregular',rng.integers(2,size=64)[tr].reshape(16,16)*1.),('wave',.5+.45*np.cos(x*np.pi/8))]:
        v,u=mosaic(rng,P,Q,k)
        X,Y=examples(v,R,T);a,b=[X@w for w in laws]
        n=((Y-a)*(b-a)).sum(1);c=((b-a)**2).sum(1)
        raw=ratio(n,c);links=np.stack([abs(delta(raw,j))<.55 for j in [-1,-2]])
        z=spread(n,c,links)
        for name,W in [('old',laws[0]+z[...,None]*(laws[1]-laws[0])),('free',adapt(X,Y,mean,None)),('direction',adapt(X,Y,mean,axis)),('random',adapt(X,Y,mean,random))]:
            rows.append([seed,case,name,err(predict(v,R,T,W),u)])
    return rows
if __name__=='__main__':write('bounded','seed case method error',test)
