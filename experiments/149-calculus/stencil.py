from geometry_test import *
def features(x,y,h,g,P,Q,mode):
    if mode=='given':z=list(spatial(y))+[y]
    elif mode=='none':z=[y]
    else:z=[np.roll(y,(a,b),(-2,-1)) for a in (-1,0,1) for b in (-1,0,1)]
    return np.stack(z+[x,pool(h,P),pool(g,Q)],-1)
def run(seed):
    rng=np.random.default_rng(1880000+seed);tr,P=geometry(rng);Q=projector(((tr//8)//2)*4+(tr%8)//2)
    f,_=simulate(rng,P,Q,12);v,u=simulate(rng,P,Q,12)
    R=alt(f,.25,1);T=resolve(f,R,cut=.65,sm=0)
    H=filt(f,.65);G=filt(H,.85);rows=[]
    for mode in ['given','none','free','point','true_regions']:
        A,B=(P,Q) if mode=='true_regions' else (R,T)
        Z=features(f[:,:-2],f[:,1:-1],H[:,1:-1],G[:,1:-1],A,B,mode)
        Z=np.concatenate([Z,f[:,2:,...,None]],-1).reshape(264,256,-1)
        cov=np.einsum('tij,tik->ijk',Z,Z)
        w=normal(diffuse(cov,0 if mode=='point' else 32)).reshape(16,16,-1)
        x=v[:,2];y=v[:,3];h=filt(v[:,:3],.65)[:,-1];g=filt(filt(v[:,:3],.65),.85)[:,-1]
        for j in range(12):
            h=.65*h+.35*y;g=.85*g+.15*h
            x,y=y,(features(x,y,h,g,A,B,mode)*w).sum(-1)
        rows.append([seed,mode,err(y,u[:,15]),*list(w.mean((0,1)))+[0.]*(12-w.shape[-1])])
    return rows
if __name__=='__main__':write('stencil','seed method error '+' '.join('w'+str(i) for i in range(12)),run)
