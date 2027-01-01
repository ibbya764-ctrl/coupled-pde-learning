from tune import *
def resolve(f,R,alpha=.65,cut=.58,sm=.7,iters=3):
    y=f[:,1:-1]
    a=pool(filt(f,alpha)[:,1:-1],R)
    Z=np.stack([y-f[:,:-2],*spatial(y),-y,a,f[:,2:]-y],-1).reshape(-1,256,6)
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
def explore(seed):
    rng=np.random.default_rng(129000+seed);tr,P=geometry(rng);Q=projector(((tr//8)//2)*4+(tr%8)//2)
    f,_=simulate(rng,P,Q,12);R=alt(f,.25,1)
    return [[seed,cut,sm,fscore(resolve(f,R,cut=cut,sm=sm),Q)] for cut in [.35,.45,.55,.65,.75,.85] for sm in [0,.4,.7,.9]]
if __name__=='__main__':
 with Pool(6) as p:save('sweep','seed threshold smoothing f1',sum(p.map(explore,range(6)),[]),3)
