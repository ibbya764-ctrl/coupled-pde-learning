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
    W=(c+grid@np.stack(axes))[:,None,None,:]
    rows=[]
    for mode in ['grid','between','outside']:
        for rep in range(8):
            q=grid[rng.integers(len(grid))] if mode=='grid' else rng.uniform([-.26,-.75,-.75,0],[.26,.75,.75,.9])
            q=q.copy()
            if mode=='outside':q[3]=1.6
            v,u=movie(rng,P,Q,q[0]+.5,*q[1:],n=1)
            X,Y=examples(v[:,:3],R,T)
            H=(X[0,0].reshape(256,12)@W[:,0,0,:].T).T
            future=imagine(np.repeat(v[0,:2,None],len(W),axis=1),W,R,T)
            obs=Y.ravel();target=u[0,15].ravel()
            order=rng.permutation(256);amp=np.argsort(-abs(v[0,1].ravel()))
            prior=H.var(0)
            for method in ['random','amplitude','static','adaptive']:
                prob=np.ones(len(W))/len(W);used=np.zeros(256,bool)
                for t in range(17):
                    if t in [0,1,2,4,8,16]:
                        rows.append([seed,mode,rep,method,t,err(prob@future,target),err(future[prob.argmax()],target),np.linalg.norm(prob@grid-q)])
                    if t==16:break
                    if method=='random':i=order[t]
                    elif method=='amplitude':i=amp[t]
                    else:
                        score=prior if method=='static' else prob@(H**2)-(prob@H)**2
                        i=np.argmax(np.where(used,-1,score))
                    assert not used[i];used[i]=True
                    l=np.log(prob+1e-300)-.5*((obs[i]-H[:,i])/.015)**2
                    prob=np.exp(l-l.max());prob/=prob.sum()
    return rows
if __name__=='__main__':write('wave','seed case rep method budget error top parameter',trial)
