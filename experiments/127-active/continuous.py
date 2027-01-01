from grow import *
from itertools import product
def imagine(v,W,R,T):
    x,y=v;h=g=x
    for _ in range(14):
        h=.65*h+.35*y;g=.85*g+.15*h
        x,y=y,(features(x,y,h,g,R,T,'free')*W).sum(-1)
    return y.reshape(len(W),256)
def trial(seed):
    np.linalg.solve=block_solve
    rng=np.random.default_rng(6150000+seed);tr,P=geometry(rng);Q=projector(((tr//8)//2)*4+(tr%8)//2)
    f,_=movie(rng,P,Q,0,0,n=12);R,T=prepare(f,evolve)
    def fit(v):return fit_field(v,R,T).mean((0,1))
    a=fit(f);b=fit(movie(rng,P,Q,1,0,n=12)[0]);c=(a+b)/2
    axes=[b-a]
    for p in [(.5,1,0,0),(.5,0,1,0),(.5,0,0,1)]:
        axes.append(fit(movie(rng,P,Q,*p,n=8)[0])-c)
    grid=np.array(list(product([-.26,0,.26],[-.75,0,.75],[-.75,0,.75],[0,.45,.9])))
    A=np.stack(axes)
    rows=[]
    for mode in ['grid','between','outside']:
        for rep in range(8):
            q=grid[rng.integers(len(grid))] if mode=='grid' else rng.uniform([-.26,-.75,-.75,0],[.26,.75,.75,.9])
            q=q.copy()
            if mode=='outside':q[3]=1.6
            v,u=movie(rng,P,Q,q[0]+.5,*q[1:],n=1)
            X,Y=examples(v[:,:3],R,T)
            V=X[0,0].reshape(256,12)
            D=V@A.T;obs=Y.ravel()-V@c;target=u[0,15].ravel()
            order=rng.permutation(256);W=[];keys=[]
            for method in ['random','adaptive']:
                mu=grid.mean(0);C=np.diag(grid.var(0));used=np.zeros(256,bool)
                for t in range(16):
                    i=order[t] if method=='random' else np.where(used,-1,((D@C)*D).sum(1)).argmax()
                    assert not used[i];used[i]=True
                    z=C@D[i];K=z/(.015**2+D[i]@z)
                    mu=mu+K*(obs[i]-D[i]@mu)
                    C=C-np.outer(K,z)
                    if t+1 in [2,4,8,16]:
                        W.append(c+mu@A);keys.append([seed,mode,rep,method,t+1,np.linalg.norm(mu-q)])
            future=imagine(np.repeat(v[0,:2,None],len(W),axis=1),np.stack(W)[:,None,None,:],R,T)
            rows.extend([r+[err(z,target)] for r,z in zip(keys,future)])
    return rows
if __name__=='__main__':write('continuous','seed case rep method budget parameter error',trial)
