from field import *
from scipy.sparse import csr_matrix
def diffuse(I,W,mode,dt=.8,n=32):
    L,U=adjacency(I,W);C=coefficients(I,L)
    if mode=='equal':C[:]=1/16
    if mode=='uncorrelated':C=np.outer(C.sum(1),C.sum(0))
    if mode=='wrong':C=C[:,[1,0,3,2]]
    ids=np.arange(256)
    ops=[csr_matrix((np.ones(sum(j>=0)),(j[j>=0],ids[j>=0])),shape=(256,256)) for j in L]
    if mode=='equal':
        ops=[sum(ops)/4];C=np.ones((1,1))
    if mode=='uncorrelated':
        ops=[sum(a*b for a,b in zip(C.sum(1),ops))];C=np.ones((1,1))
    E=np.array([np.array(o.sum(0)).ravel() for o in ops])
    rate=E.T@C@E
    K=np.zeros((2,256,256))
    for h in [0,1]:
        seen=I[h]>=0;fixed=I[h,seen]
        Q=K[h];Q[seen,fixed]=1
        for _ in range(n):
            flow=-rate*Q
            for i,j in zip(*np.nonzero(C)):
                flow+=C[i,j]*(ops[j]@(ops[i]@Q).T).T
            Q+=dt*flow
            Q[seen]=0;Q[seen,fixed]=1
    return K
def control(seed):
    r=np.random.default_rng(2060000+seed)
    net=np.load('cache%dcurved.npz'%seed);ix,M,P=net['ix'],net['W'],net['perm']
    hide=(r.random((2,16,16))<.15).reshape(2,256)[:,P]
    out=[]
    for graph,truth in [('grid',ix),('random',np.stack([r.permutation(256) for _ in range(2)]))]:
        I,W=observe(hide,truth,M)
        for mode in (['learn','equal','uncorrelated','wrong','refine'] if graph=='grid' else ['learn']):
            K=diffuse(I,W,mode,.4 if mode=='refine' else .8,64 if mode=='refine' else 32)
            v=K[hide];j=v.argmax(1);ok=v.max(1)>.05
            if mode=='learn' and graph=='grid':
                J,_,_=evolve(I,W)
                assert np.array_equal(J[hide],np.where(ok,j,-1))
            out.append([seed,graph,mode,(ok&(j==truth[hide])).mean(),(ok&(j!=truth[hide])).mean(),(j==truth[hide]).mean(),v.max(1).mean()])
    return out
if __name__=='__main__':save(control,'control','seed graph mode recovery wrong argmax peak')
