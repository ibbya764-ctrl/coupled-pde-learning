from geometry_test import *
def features(x,y,h,g,P,Q,mode):
    if mode=='given':z=list(spatial(y))+[y]
    elif mode=='none':z=[y]
    else:z=[np.roll(y,(a,b),(-2,-1)) for a in (-1,0,1) for b in (-1,0,1)]
    return np.stack(z+[x,pool(h,P),pool(g,Q)],-1)
from online import world
def taps(y):
    return [np.roll(y,(i,j),(-2,-1)) for i in [-1,0,1] for j in [-1,0,1] if (i,j)!=(0,0)]

def alt(f,threshold,rate):
    y=f[:,1:-1]
    D=np.stack([y-f[:,:-2],*taps(y),-y,f[:,2:]-y],-1)
    Z=(D[:,1:]-rate*D[:,:-1]).reshape(-1,256,11)
    G=np.einsum('tij,tik->ijk',Z,Z)
    for it in range(4):
        w=normal(diffuse(G))
        r=Z[:,:,-1]-np.einsum('tij,ij->ti',Z[:,:,:-1],w)
        M=links(r,threshold)
        if it==3:break
        g=np.zeros_like(G)
        for i,j in neighbors():
            delta=Z[:,i]-Z[:,j]
            v=np.einsum('tij,tik->ijk',delta,delta)*M[i,j,None,None]
            g[i]+=v;g[j]+=v
        G=g+.002*G
    return conduct(M)

def resolve(f,R,alpha=.65,cut=.58,sm=.7,iters=3):
    y=f[:,1:-1]
    a=pool(filt(f,alpha)[:,1:-1],R)
    Z=np.stack([y-f[:,:-2],*taps(y),-y,a,f[:,2:]-y],-1).reshape(-1,256,12)
    G=np.einsum('tij,tik->ijk',Z,Z)
    for it in range(iters):
        w=normal(diffuse(G))
        r=Z[:,:,-1]-np.einsum('tij,ij->ti',Z[:,:,:-1],w)
        r=filt(r.reshape(len(f),-1,256),sm).reshape(-1,256)@R
        M=links(r,cut)
        if it+1==iters:break
        g=np.zeros_like(G)
        for i,j in neighbors():
            delta=Z[:,i]-Z[:,j]
            g0=np.einsum('tij,tik->ijk',delta,delta)*M[i,j,None,None]
            g[i]+=g0;g[j]+=g0
        G=g+.005*G
    return conduct(M,96)
def run(seed):
    rng=np.random.default_rng(2150000+seed);tr,P=geometry(rng);Q=projector(((tr//8)//2)*4+(tr%8)//2)
    f,_=world(rng,P,Q,12,seed%2);v,u=world(rng,P,Q,12,seed%2)
    R=alt(f,.25,1);T=resolve(f,R,cut=.65,sm=0)
    H=filt(f,.65);G=filt(H,.85);rows=[]
    for mode in ['free','given','true_regions']:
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
if __name__=='__main__':write('blind','seed method error '+' '.join('w'+str(i) for i in range(12)),run)
