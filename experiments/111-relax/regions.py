from lab import *
from scipy.sparse.csgraph import connected_components
def projector(labels):
    m=labels[:,None]==labels[None,:]
    return m/m.sum(1,keepdims=True)
def pool(x,P):return (x.reshape(-1,256)@P).reshape(x.shape)
def trace(u):
    h=u[:,0];arr=[h]
    for j in range(1,u.shape[1]):
        h=.65*h+.35*u[:,j];arr.append(h)
    return np.stack(arr,1)
def make2(rng,P,n,coarse,sigma):
    x,y=waves(int(rng.integers(2**30)),.15,n,1,(1,6),2)[0].transpose(1,0,2,3)
    h=x;arr=[x,y]
    for j in range(22):
        h=.65*h+.35*y
        a,b=spatial(y)
        x,y=y,y+.90*(y-x)+.21*a+.14*b+.18*coarse*(pool(h,P)-y)
        arr.append(y)
    u=np.stack(arr,1)
    return u+rng.normal(0,sigma,u.shape),u
def learn_regions(f):
    y=f[:,1:-1];t=f[:,2:]-y
    h=trace(f)[:,1:-1]
    idx=np.arange(256).reshape(16,16)
    neighbors=np.stack([np.roll(idx,(i,j),(0,1)) for i in range(-2,3) for j in range(-2,3)],-1).reshape(256,-1)
    X=np.stack([y-f[:,:-2],*spatial(y),-y],-1).reshape(-1,256,4).transpose(1,0,2)
    L=h.reshape(-1,256).T[neighbors].transpose(0,2,1)
    Z=np.concatenate((X,L),2)
    C=Z.swapaxes(1,2)
    w=np.linalg.solve(C@Z+.002*Z.shape[1]*np.eye(Z.shape[2]),C@t.reshape(-1,256).T[:,:,None])[:,:,0]
    M=np.zeros((256,256));M[np.arange(256)[:,None],neighbors]=w[:,4:]
    edges=np.minimum(M,M.T)>.014
    return connected_components(edges,directed=False)[1],M
def run_reg(seed):
    rng=np.random.default_rng(94000+seed)
    y,x=np.indices((16,16))
    default=(8*(y//2)+x//2).ravel()
    # irregular Voronoi assignment to one randomly perturbed centre per 2 by 2 block
    anchors=np.indices((8,8)).reshape(2,-1).T*2+.5+rng.uniform(-.85,.85,(64,2))
    delta=(np.indices((16,16)).reshape(2,-1).T[:,None]-anchors+8)%16-8
    truth=(delta**2).sum(2).argmin(1)
    P=projector(truth);out=[]
    for coarse,sigma,n in [(1,.012,10),(1,.04,10),(1,.012,3),(0,.012,10)]:
        f,_=make2(rng,P,n,coarse,sigma)
        g,u=make2(rng,P,4,coarse,sigma)
        label,M=learn_regions(f)
        if seed==0 and coarse and n==10 and sigma==.012:np.savez('regions.npz',truth=truth,labels=label,M=M)
        for name,l in [('learn',label),('actual',truth),('preset',default),('none',np.arange(256))]:
            R=projector(l)
            z=f[:,1:-1]
            Z=np.stack([z-f[:,:-2],*spatial(z),pool(trace(f)[:,1:-1],R)-z],-1).reshape(-1,4)
            if name=='none':Z[:,3]=0
            w=np.linalg.lstsq(Z,(f[:,2:]-z).ravel(),rcond=None)[0]
            a,b=g[:,2],g[:,3];h=trace(g[:,:3])[:,-1]
            for j in range(12):
                h=.65*h+.35*b
                dx,dy=spatial(b)
                a,b=b,b+w[0]*(b-a)+w[1]*dx+w[2]*dy+w[3]*(pool(h,R)-b)
            pred=np.triu(R>0,1);actual=np.triu(P>0,1)&bool(coarse)
            f1=2*(pred&actual).sum()/max(1,pred.sum()+actual.sum())
            out.append([seed,coarse,sigma,n,name,len(set(l)),pred.sum(),f1,w[-1],err(b,u[:,15])])
    return out
if __name__=='__main__':
 with Pool(6) as p:rows=sum(p.map(run_reg,rngs),[])
 with open('regions.csv','w') as f:
    w=csv.writer(f);w.writerow('seed coarse noise samples method groups pairs f1 coefficient error'.split());w.writerows(rows)
 for key in sorted(set(tuple(r[1:5]) for r in rows)):
    v=np.array([r[5:] for r in rows if tuple(r[1:5])==key])
    print(key,v.mean(0).round(4))
