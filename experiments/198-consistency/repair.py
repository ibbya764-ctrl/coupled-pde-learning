from experiment import *
from connection import change,rot,step
def smooth(W,mask,align=True):
    A,B=mask[...,0,0]
    intact=(A*B*np.roll(B,-1,0)*np.roll(A,-1,1))[...,None,None]
    R0=square(W)*intact
    F=relax(W,1-mask,80)
    R=R0.copy()
    for k in range(12):
        avg=0.
        for j in [0,1]:
            P=F[j];Q=np.roll(P,(-1,-1),(0,1))
            if align:
                avg+=T(Q)@np.roll(R,-1,j)@P+np.roll(Q@R@T(P),1,j)
            else:avg+=np.roll(R,-1,j)+np.roll(R,1,j)
        R=R0+(1-intact)*avg*.25
    for _ in range(40):
        A,B=F
        C=np.roll(B,-1,0);D=np.roll(A,-1,1)
        E=C@A-D@B-R
        g=np.stack([T(C)@E-np.roll(E@T(B),1,1),T(D)@(-E)+np.roll(E@T(A),1,0)])
        F-=.1*g*(1-mask)
    return F
def run(seed):
    r=np.random.default_rng(2020000+seed)
    data=np.load('data%d.npz'%seed);m=np.load('model%d.npz'%seed)
    origin=data['origin'];Z=data['N'][-1]
    mask=(r.random((2,16,16,1,1))>.15).astype(float)
    block=np.ones_like(mask);block[:,:6,:6]=0
    block=np.roll(block,tuple(r.integers(16,size=2)),(1,2))
    out=[]
    for kind in ['flat','curved','rough']:
        d=data if kind=='curved' else np.load(kind+'%d.npz'%seed)
        M=d['M'];Y=d['Y']
        X=data['X'][-1]
        goal1=np.stack([step(M,X,j) for j in [0,1]])
        x,y,*_=sample(r,1+goal1[...,0].reshape(-1,16),goal1[...,1].reshape(-1,16),.003)
        G=infer(x,y,m['w'],m['B'],8).mean(2).reshape(2,16,16,2)-origin
        G=np.stack([np.roll(G[j],-1,j) for j in [0,1]])
        W=scaled(data['N'][:-1],Y)
        tests=[]
        for route,actions in [('xy',[0]*4+[1]*4),('yx',[1]*4+[0]*4),('zigzag',[0,1]*4)]:
            goal=path(M,X,actions)
            _,_,a,b,u,v=sample(r,1+goal[...,0],goal[...,1],0.)
            tests.append((route,actions,a[1],b[1],np.stack([u,v])))
        for label,keep in [('scatter',mask),('block',block)]:
            # edgewise learner is separable. Mask before learning to avoid any use of absent targets.
            obs=np.stack([np.roll(keep[j],1,j) for j in [0,1]])[...,0]
            F=scaled(data['N'][:-1],Y*obs)
            np.testing.assert_allclose(W*keep,F)
            methods=dict(empty=F,equal=relax(F,1-keep,120),plain=smooth(F,keep,False),aligned=smooth(F,keep),complete=W)
            if seed==1:np.savez(label+kind+'.npz',**methods,keep=keep)
            Q=rot(r.uniform(-np.pi,np.pi,(16,16)))
            gauge=rel(smooth(change(F,Q),keep),change(methods['aligned'],Q))
            for name,L in methods.items():
                if name!='complete':assert np.max(abs(keep*(F-L)))<1e-10
                edge=rel(apply(L,Z)*(1-keep[...,0]),G*(1-keep[...,0]))
                for route,actions,a,b,target in tests:
                    q=path(L,Z,actions)+origin
                    u,v=rollout(a,b,m['w']+(q@m['B'])[:,:,None,:])
                    out.append([seed,kind,label,name,route,rel(np.stack([u,v]),target),edge,gauge])
    return out
if __name__=='__main__':save(run,'repair','seed kind case method route error edge gauge')
