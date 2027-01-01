from joint import *
from scipy.sparse import csr_matrix
ids=np.arange(256).reshape(16,16)
def neighbors():
    for shift in [(0,1),(1,0),(1,1),(1,-1)]:
        yield ids.ravel(),np.roll(ids,shift,(0,1)).ravel()
def normal(A):
    return np.linalg.solve(A[:,:-1,:-1]+1e-7*np.eye(A.shape[1]-1),A[:,:-1,-1,None])[:,:,0]
def diffuse(A,n=32):
    z=A.reshape((16,16,-1))
    for _ in range(n):
        z=.2*(z+sum(np.roll(z,s,k) for k in [0,1] for s in [-1,1]))
    return z.reshape(A.shape)
def links(r,threshold):
    r=r-r.mean(0);r=r/np.maximum(np.linalg.norm(r,axis=0),1e-10)
    M=np.zeros((256,256))
    for i,j in neighbors():
        a=(r[:,i]*r[:,j]).sum(0)
        M[i,j]=M[j,i]=np.clip((a-threshold)/.1,0,1)
    return M
def conduct(M,steps=24):
    A=M/(1+np.maximum(M.sum(0)[:,None],M.sum(0)[None,:]))
    A+=np.diag(1-A.sum(0))
    B=csr_matrix(A);P=np.eye(256)
    for _ in range(steps):P=B@P
    return P
def learn(f,threshold=.56):
    y=f[:,1:-1]
    Z=np.stack([y-f[:,:-2],*spatial(y),-y,f[:,2:]-y],-1).reshape(-1,256,5)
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
    return conduct(M),M,r
def fscore(R,P):
    pred=np.triu(R>.02,1);truth=np.triu(P>0,1)
    return 2*(pred&truth).sum()/max(1,pred.sum()+truth.sum())
def geometry(rng):
    anchors=np.indices((8,8)).reshape(2,-1).T*2+.5+rng.uniform(-.85,.85,(64,2))
    d=(np.indices((16,16)).reshape(2,-1).T[:,None]-anchors+8)%16-8
    truth=(d*d).sum(2).argmin(1)
    return truth,projector(truth)
def forecast2(f,g,R):
    z=f[:,1:-1]
    Z=np.stack([z-f[:,:-2],*spatial(z),pool(trace(f)[:,1:-1],R)-z],-1).reshape(-1,4)
    w=np.linalg.lstsq(Z,(f[:,2:]-z).ravel(),rcond=None)[0]
    a,b=g[:,2],g[:,3];h=trace(g[:,:3])[:,-1]
    for j in range(12):
        h=.65*h+.35*b
        dx,dy=spatial(b)
        a,b=b,b+w[0]*(b-a)+w[1]*dx+w[2]*dy+w[3]*(pool(h,R)-b)
    return b
def trial(seed):
    rng=np.random.default_rng(96000+seed)
    truth,P=geometry(rng);rows=[]
    for coarse,sigma,n in [(1,.012,10),(1,.04,10),(1,.012,3),(0,.012,10)]:
        f,_=make2(rng,P,n,coarse,sigma)
        g,u=make2(rng,P,4,coarse,sigma)
        R,M,r=learn(f)
        if seed==0 and coarse and n==10 and sigma==.012:np.savez('cells.npz',M=M,P=P,R=R)
        for name,T in [('local',R),('cluster',projector(shared_motion(f)[0])),('known',P),('isolated',np.eye(256))]:
            rows.append([seed,coarse,sigma,n,name,fscore(T,P*coarse),err(forecast2(f,g,T),u[:,15])])
    return rows
def save(fn,head,rows,skip):
    with open(fn+'.csv','w') as f:
        w=csv.writer(f);w.writerow(head.split());w.writerows(rows)
    for key in sorted(set(tuple(r[1:skip]) for r in rows)):
        v=np.array([r[skip:] for r in rows if tuple(r[1:skip])==key])
        print(key,v.mean(0).round(5))
if __name__=='__main__':
 with Pool(8) as p:save('local','seed coarse sigma n method f1 error',sum(p.map(trial,rngs),[]),5)
