from reuse import *
def sweep(T,rho,pairs):
    return (T+rho/len(pairs)*sum(T.swapaxes(i,j) for i,j in pairs))/(1+abs(rho))
def response(X,T):
    n=len(T);v=T.reshape(n,-1)
    v=X[:,0,:]@v
    for i in range(1,n):
        v=np.einsum('ij,ijk->ik',X[:,i,:],v.reshape(len(X),n,-1))
    return v.ravel()
def trial(seed):
    r=np.random.default_rng(9650000+seed);rows=[]
    q=learn_ratio(r,seed,2)
    for n in [3,4,5,6]:
        pairs=list(itertools.combinations(range(n),2))
        adj=[(i,i+1) for i in range(n-1)]
        X=sample(r,n,256);y=np.linalg.det(X)
        T=r.normal(size=(n,)*n)
        usable=np.zeros_like(T,bool)
        usable[tuple(np.array(list(itertools.permutations(range(n)))).T)]=True
        for key,rho,links in [('field',q,pairs),('adjacent',q,adj),('positive',abs(q),pairs)]:
            V=T.copy()
            for t in range(65):
                if t in (0,8,24,64):
                    scaled=V/V[tuple(range(n))]
                    v=response(X,scaled);leak=np.sum(V[~usable]**2)/np.sum(V**2)
                    rows.append([seed,n,key,t,leak,*stats(v,y)])
                    if seed==0 and n==4 and key=='field':np.save('field%d.npy'%t,V)
                if t!=64:V=sweep(V,rho,links)
    return rows
if __name__=='__main__':save(trial,'exchange','seed n method step repeated error sign')
