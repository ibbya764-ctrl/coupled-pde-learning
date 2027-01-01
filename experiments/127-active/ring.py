import numpy as np,csv
from multiprocessing import Pool
N=196
def returns(edges,steps=16):
    # one impulse at each possible location in parallel, time evolution along last axis
    U=np.eye(N)
    for j in range(steps):
        f=.23*edges*(np.roll(U,-1,axis=1)-U)
        U+=f-np.roll(f,1,axis=1)
    assert np.allclose(U.sum(1),1)
    return np.diag(U).copy()
def library():
    intact=np.ones(N);broken=intact.copy();broken[0]=0
    r=returns(broken)
    return np.array([returns(intact)]+[np.roll(r,i) for i in range(N)])
def trial(seed):
    rng=np.random.default_rng(6000000+seed);lib=library();rows=[]
    for rep in range(24):
        idx=rng.choice(N,49,replace=False)
        visible=np.ones(N,bool);visible[idx]=False
        # Treat only runs of 2 or more missing positions as candidate interruptions.
        candidate=(~visible)&(~np.roll(visible,-1))
        if candidate.sum()<2:continue
        possible=np.where(candidate)[0]
        j,k=rng.choice(possible,2,replace=False)
        ids=np.where(visible)[0];H=lib[np.r_[0,1+possible]][:,ids]
        prior=np.r_[.5,np.full(len(possible),.5/len(possible))]
        sigma=.006
        noise=rng.normal(0,sigma,(16,len(ids)))
        order=rng.permutation(len(ids))
        # distance to nearest candidate cut, used for a geometry-only baseline
        offset=abs((ids[:,None]-possible-.5+N/2)%N-N/2)
        near=np.argsort(offset.min(1)+rng.random(len(ids))*.01)
        for case in ['closed','cut','weak','double']:
            if case=='closed':truth=H[0]
            elif case=='cut':truth=lib[j+1,ids]
            else:
                edges=np.ones(N);edges[j]=.25 if case=='weak' else 0
                if case=='double':edges[k]=0
                truth=returns(edges)[ids]
            for method in ['random','near','static','adaptive']:
                p=prior.copy();used=np.zeros(len(ids),bool)
                static=prior@(H**2)-(prior@H)**2
                for t in range(16):
                    if method=='random':a=order[t]
                    elif method=='near':a=near[t]
                    else:
                        score=static if method=='static' else p@(H**2)-(p@H)**2
                        a=np.argmax(np.where(used,-1,score))
                    assert not used[a];used[a]=True
                    y=truth[a]+noise[t,a]
                    logp=np.log(p+1e-300)-.5*((H[:,a]-y)/sigma)**2
                    p=np.exp(logp-logp.max());p/=p.sum()
                    if t in [0,3,7,15]:
                        rows.append([seed,rep,case,method,t+1,p[0],int(p[0]>.5),int(possible[p[1:].argmax()]==j),np.sqrt(np.mean((p@H-truth)**2))])
    return rows
if __name__=='__main__':
    with Pool(4) as pool:res=pool.map(trial,range(32))
    with open('ring.csv','w') as f:
        w=csv.writer(f);w.writerow('seed rep case method budget pclosed closed located rmse'.split())
        for a in res:w.writerows(a)
