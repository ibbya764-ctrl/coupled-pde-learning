from hierarchy import *
def alt(f,threshold,rate):
    y=f[:,1:-1]
    D=np.stack([y-f[:,:-2],*spatial(y),-y,f[:,2:]-y],-1)
    Z=(D[:,1:]-rate*D[:,:-1]).reshape(-1,256,5)
    G=np.einsum('tij,tik->ijk',Z,Z)
    for it in range(4):
        w=normal(diffuse(G))
        r=Z[:,:,-1]-np.einsum('tij,ij->ti',Z[:,:,:4],w)
        M=links(r,threshold)
        if it==3:break
        g=np.zeros_like(G)
        for i,j in neighbors():
            delta=Z[:,i]-Z[:,j]
            v=np.einsum('tij,tik->ijk',delta,delta)*M[i,j,None,None]
            g[i]+=v;g[j]+=v
        G=g+.002*G
    return conduct(M)
def test(s):
    rng=np.random.default_rng(s+129000);tr,P=geometry(rng)
    Q=projector(((tr//8)//2)*4+(tr%8)//2)
    f,_=simulate(rng,P,Q,12)
    out=[]
    for rate in [0,.35,.65,.85,1]:
        for h in [.25,.45,.6,.7,.8,.875]:
            R=alt(f,h,rate)
            out.append([s,rate,h,fscore(R,P)])
    return out
if __name__=='__main__':
 with Pool(6) as p:save('tune','seed rate threshold f1',sum(p.map(test,range(6)),[]),3)
