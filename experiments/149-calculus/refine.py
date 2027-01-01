from regions import *
from scipy.cluster.hierarchy import linkage,fcluster
from scipy.spatial.distance import squareform
def shared_motion(f):
    y=f[:,1:-1]
    data=np.stack([y-f[:,:-2],*spatial(y),-y,f[:,2:]-y],-1).reshape(-1,256,5)
    # estimate the spatially common law then compare time series of local residuals
    Z=data.reshape(-1,5)
    w=np.linalg.lstsq(Z[:,:4],Z[:,4],rcond=None)[0]
    for iteration in range(4):
        R=data[:,:,4]-data[:,:,:4]@w
        R-=R.mean(0)
        corr=np.corrcoef(R.T)
        aff=np.round(np.clip((corr+corr.T)/2,-1,1),10)
        np.fill_diagonal(aff,1.)
        lab=fcluster(linkage(squareform(1-aff),method='average'),.45,criterion='distance')
        if iteration==3:break
        a,b=np.where(np.triu(lab[:,None]==lab[None,:],1))
        if not len(a):break
        C=(data[:,a]-data[:,b]).reshape(-1,5)
        w=np.linalg.lstsq(C[:,:4],C[:,4],rcond=None)[0]
    return lab,aff
def run_reg(seed):
    rng=np.random.default_rng(96000+seed)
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
        label,M=shared_motion(f)
        if seed==0 and coarse and n==10 and sigma==.012:np.savez('refined.npz',truth=truth,labels=label,M=M)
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
 with open('refined.csv','w') as f:
    w=csv.writer(f);w.writerow('seed coarse noise samples method groups pairs f1 coefficient error'.split());w.writerows(rows)
 for key in sorted(set(tuple(r[1:5]) for r in rows)):
    v=np.array([r[5:] for r in rows if tuple(r[1:5])==key])
    print(key,v.mean(0).round(4))
