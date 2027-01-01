from stencil import *
def world(rng,P,Q,count,b):
    x,y=waves(int(rng.integers(2**30)),.15,count,1,(1,6),2)[0].transpose(1,0,2,3)
    h=g=x;arr=[x,y]
    for j in range(22):
        h=.65*h+.35*y;g=.85*g+.15*h
        def second(d):return sum(np.roll(y,(s*d[0],s*d[1]),(-2,-1)) for s in [-1,1])-2*y
        a,c=([(1,1),(1,-1)] if b else [(0,1),(1,0)])
        x,y=y,y+.87*(y-x)+.21*second(a)+.14*second(c)+.16*(pool(h,P)-y)+.105*(pool(g,Q)-y)
        arr.append(y)
    u=np.stack(arr,1)
    return u+rng.normal(0,.006,u.shape),u
def moments(f,P,Q):
    H=filt(f,.65);G=filt(H,.85)
    Z=features(f[:,:-2],f[:,1:-1],H[:,1:-1],G[:,1:-1],P,Q,'free')
    Z=np.concatenate([Z,f[:,2:,...,None]],-1).reshape(-1,256,13)
    return diffuse(np.einsum('tij,tik->ijk',Z,Z),8)
def run_online(seed):
    rng=np.random.default_rng(2250000+seed);tr,P=geometry(rng);Q=projector(((tr//8)//2)*4+(tr%8)//2)
    base=moments(world(rng,P,Q,8,0)[0],P,Q)/8
    memories=[base.copy() for _ in range(3)];rows=[]
    for block,b in enumerate([0,1,0,1]):
        f,u=world(rng,P,Q,10,b)
        for i in range(10):
            v=f[i:i+1]
            w=np.stack([normal(m).reshape(16,16,12) for m in memories])
            h=g=x=v[:,0];y=v[:,1];loss=0
            for t in range(1,15):
                h=.65*h+.35*y;g=.85*g+.15*h
                Z=features(x,y,h,g,P,Q,'free')
                if t<3:
                    loss=loss+((w*Z).sum(-1)-v[:,t+1])**2
                    x,y=y,v[:,t+1]
                else:
                    if t==3:
                        choice=loss.sum((1,2)).argmin();original=loss[:3].sum((1,2)).argmin()
                        h,g,x,y=[np.repeat(z,len(memories),axis=0) for z in [h,g,x,y]]
                    x,y=y,(w*Z).sum(-1)
            errors=[err(z,u[i,15]) for z in y]
            rows.append([seed,block,i,choice,len(memories),errors[original],errors[choice],*w[choice].mean((0,1))[:9]])
            obs=moments(v,P,Q)
            if err(y[choice],v[0,15])>.25:memories.append(obs.copy())
            for j,r in enumerate([0,.75,1.]):memories[j]=r*memories[j]+(1-r)*obs
    return rows
if __name__=='__main__':write('archive','seed block i choice size original selected '+' '.join('w'+str(i) for i in range(9)),run_online)
