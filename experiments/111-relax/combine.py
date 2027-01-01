from recall import *
def mosaic(rng,P,Q,k):
    x,y=waves(int(rng.integers(2**30)),.15,8,1,(1,6),2)[0].transpose(1,0,2,3)
    h=g=x;arr=[x,y]
    for _ in range(14):
        h=.65*h+.35*y;g=.85*g+.15*h
        def diff(d):return sum(np.roll(y,(s*d[0],s*d[1]),(-2,-1)) for s in [-1,1])-2*y
        a=.21*diff((0,1))+.14*diff((1,0))
        b=.21*diff((1,1))+.14*diff((1,-1))
        x,y=y,y+.87*(y-x)+(1-k)*a+k*b+.16*(pool(h,P)-y)+.105*(pool(g,Q)-y)
        arr.append(y)
    u=np.stack(arr,1)
    return u[:,:4]+rng.normal(0,.006,u[:,:4].shape),u[:,15]
def trial(seed):
    np.linalg.solve=block_solve
    rng=np.random.default_rng(3010000+seed);tr,P=geometry(rng);Q=projector(((tr//8)//2)*4+(tr%8)//2)
    f,_=world(rng,P,Q,12,0);R,T=prepare(f,evolve)
    laws=[]
    for data in [f,world(rng,P,Q,12,1)[0]]:
        X,Y=examples(data,R,T)
        w=plastic(X,Y,2,mu=.06,w=plastic(X,Y,12))
        laws.append(w.mean((0,1)))
    y,x=np.indices((16,16));rows=[]
    for case,k in [('half',1.*(x<8)),('irregular',rng.integers(2,size=64)[tr].reshape(16,16)*1.),('wave',.5+.45*np.cos(x*np.pi/8))]:
        v,u=mosaic(rng,P,Q,k)
        X,Y=examples(v,R,T);a,b=[X@w for w in laws]
        n=((Y-a)*(b-a)).sum(1);c=((b-a)**2).sum(1)
        raw=ratio(n,c)
        links=np.stack([abs(delta(raw,j))<.55 for j in [-1,-2]])
        guesses=dict(global_rule=ratio(n.sum((1,2),keepdims=True),c.sum((1,2),keepdims=True)),raw=raw,smooth=fixed(n,c),guard=spread(n,c,links),known=k)
        for key,z in guesses.items():
            W=laws[0]+z[...,None]*(laws[1]-laws[0])
            rows.append([seed,case,key,err(predict(v,R,T,W),u),np.mean(abs(z-k))])
        if seed==0:np.savez(case+'.npz',truth=k,raw=raw[0],smooth=guesses['smooth'][0],guard=guesses['guard'][0])
    return rows
if __name__=='__main__':write('combine','seed case method error mae',trial)
