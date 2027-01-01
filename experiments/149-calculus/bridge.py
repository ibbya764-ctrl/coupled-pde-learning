from pairing import allpairs
from reuse import sample,teacher,stats,save
from direct import plastic
import numpy as np
def train(X,Y,D):
    n=X.shape[-1]
    w=np.zeros((16,16,n))
    for i in range(384):
        x=X[i%len(X)];y=Y[i%len(Y)]
        e=y-(w*x).sum(-1)
        w=w+.65*x*(e/(.001+(x*x).sum(-1)))[...,None]
        if D:w=(1-4*D)*w+D*sum(np.roll(w,s,j) for j in (0,1) for s in [-1,1])
    return w
def run(seed):
    r=np.random.default_rng(11400000+seed);A=sample(r,3,4096)
    X=allpairs(A,seed).reshape(16,16,16,81);Y=teacher(A,seed).reshape(16,16,16)
    T=sample(r,3,512);Z=allpairs(T,seed);truth=teacher(T,seed)
    rows=[]
    for D in [0,.16]:
        if seed==0:
            assert np.array_equal(train(X[...,:12],Y,D),plastic(X[...,:12],Y,24,D=D))
        w=train(X,Y,D).reshape(256,81)
        for method,W in [('sites',w),('mean',w.mean(0,keepdims=True))]:
            p=Z@W.T
            error=np.mean(np.linalg.norm(p-truth[:,None],axis=0)/np.linalg.norm(truth))
            matches=(abs(W.reshape(-1,9,9)).argmax(-1)==np.arange(9)).mean()
            rows.append([seed,D,method,error,matches])
    return rows
if __name__=='__main__':save(run,'bridge','seed diffusion method error matches')
