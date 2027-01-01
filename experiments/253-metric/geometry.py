from expanded import *
from scipy.spatial import cKDTree
def metric(F,spread=.08,steps=24):
    T=F@F.transpose(0,2,1)
    g=np.zeros_like(T)
    for _ in range(steps):
        g+=.25*(T-g)+spread*lap(g[None])[0]
    return g
def filter_g(g,lam=.04):
    return np.linalg.solve(g+lam*np.eye(16),g)+.001*np.eye(16)
def local(Z,n=48):
    v=cKDTree(Z).query(Z[::8],k=n)[1]
    P=Z[v];P-=P.mean(1,keepdims=True)
    return rank(np.linalg.svd(P,compute_uv=False))
def run(seed):
    label,(x,y,_,_),(X,Y,Z,W)=world(seed)
    A,B=train(x,y,'field',seed)
    F=A@B
    S=(x.transpose(0,2,1)@x).mean(0)/96;R=(x.transpose(0,2,1)@y).mean(0)/96
    pooled=np.linalg.solve(S+.15*np.eye(16),R)
    g=metric(F)
    assert np.linalg.eigvalsh(g).min()>-1e-10
    H=filter_g(g)
    raw=np.broadcast_to(np.eye(16),F.shape)
    reps={'raw':raw,'hidden':A,'prediction':F,'metric':H,'local_metric':filter_g(metric(F,0)),'pooled':np.broadcast_to(pooled,F.shape),'clean':raw}
    rows=[]
    for name,M in reps.items():
        for j in range(6):
            group=np.where(label==j)[0]
            for i in group[[0,len(group)//2,-1]]:
                z=(Z[i] if name=='clean' else X[i])@M[i]
                for n in (16,48):
                    r=local(z,n)
                    rows.append([seed,name,names[j],i,n,np.median(r),np.mean(r==intrinsic[j])])
    if seed==49:np.savez('example.npz',label=label,X=X,H=H,A=A,g=g)
    np.savez(f'params{seed}.npz',A=A,B=B,H=H)
    return rows
if __name__=='__main__':
    with Pool(3) as p:rows=p.map(run,range(49,65),chunksize=1)
    with open('geometry.csv','w') as f:
        w=csv.writer(f);w.writerow('seed mode family site k median correct'.split())
        for a in rows:w.writerows(a)
