from physical import *
from normalized import scaled
from connection import T,path,rel,apply
def square(W):
    A,B=W
    C=np.roll(B,-1,0);D=np.roll(A,-1,1)
    return C@A-D@B
def grad(W):
    A,B=W
    C=np.roll(B,-1,0);D=np.roll(A,-1,1)
    R=C@A-D@B
    return np.stack([T(C)@R-np.roll(R@T(B),1,1),
                     np.roll(R@T(A),1,0)-T(D)@R])
def relax(W,rate,n):
    v=W.copy()
    for _ in range(n):v-=.10*grad(v)*rate
    return v
def learn(N,Y,mask):
    F=scaled(N,Y)*mask
    # compare the direction of route discrepancies across disjoint halves
    U=square(scaled(N[::2],Y[::2])*mask)
    V=square(scaled(N[1::2],Y[1::2])*mask)
    A,B=mask[...,0,0]
    ok=A*B*np.roll(B,-1,0)*np.roll(A,-1,1)
    def dot(u,v):return ((u*v).sum((-1,-2))*ok).sum()
    repeat=2*dot(U,V)/(dot(U,U)+dot(V,V)+1e-12)
    moves=['raw','short','long','select']
    methods=[F,relax(F,mask,2),relax(F,mask,80),relax(F,mask,2 if repeat<.5 else 0)]
    if not mask.all():
        # Isolated unobserved links may be inferred from neighbouring paths
        methods=[F,relax(F,1-mask,2),relax(F,1-mask,80),relax(F,1-mask,40)]
    return dict(zip(moves,methods)),repeat
def trial(seed):
    r=np.random.default_rng(1990000+seed)
    m=np.load('model%d.npz'%seed);data=np.load('data%d.npz'%seed)
    N=data['N'][:-1];origin=data['origin'];Z=data['N'][-1]
    mask=(r.random((2,16,16,1,1))>.15).astype(float)
    out=[]
    for kind in ['flat','curved']:
        d=np.load('flat%d.npz'%seed) if kind=='flat' else data
        M=d['M'];Y=d['Y']
        tests=[]
        for route,actions in [('xy',[0]*4+[1]*4),('yx',[1]*4+[0]*4),('zigzag',[0,1]*4)]:
            goal=path(M,data['X'][-1],actions)
            _,_,a,b,u,v=sample(r,1+goal[...,0],goal[...,1],0.)
            tests.append((route,actions,a[1],b[1],np.stack([u,v])))
        for case,mask0 in [('full',np.ones_like(mask)),('missing',mask)]:
            f,repeat=learn(N,Y,mask0)
            if case=='missing':f.pop('select')
            if seed==1:np.savez(kind+'_'+case+'.npz',**f,mask=mask0)
            for name,W in f.items():
                gap=np.sqrt(np.mean(square(W)**2))
                for route,actions,a,b,target in tests:
                    q=path(W,Z,actions)+origin
                    u,v=rollout(a,b,m['w']+(q@m['B'])[:,:,None,:])
                    out.append([seed,kind,case,name,route,rel(np.stack([u,v]),target),gap,repeat])
    return out
if __name__=='__main__':save(trial,'outcomes','seed kind case method route error gap repeat')
