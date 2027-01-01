from physical import *
from normalized import scaled
from connection import rot,change,path,step,train,T,rel,apply
def experiment(seed):
    r=np.random.default_rng(1810000+seed)
    m=np.load('model%d.npz'%seed);w,B=m['w'],m['B']
    def sense(f):
        x,y,*_=sample(r,1+f[...,0],f[...,1],.003)
        return infer(x,y,w,B,8).mean(2)
    def probes(n):
        phi=r.uniform(-np.pi,np.pi,(n,16,16))
        radius=.21*np.sqrt(r.random(phi.shape))
        return np.stack([radius*np.cos(phi),radius*np.sin(phi)],-1)
    def encode(f):
        return sense(f.reshape(-1,16,2)).reshape(f.shape)
    origin=sense(np.zeros((8,16,2))).mean((0,1))
    rows=[]
    i,j=np.indices((16,16))
    for kind in ['flat','curved']:
        angle=np.zeros((2,16,16))
        if kind=='curved':angle[1]=.42*np.sin(i*np.pi/8+r.uniform(0,6.28))
        M=change(rot(angle),rot(r.uniform(-np.pi,np.pi,(16,16))))
        X=probes(24)
        N=encode(X)-origin
        Y=np.stack([encode(np.stack([step(M,f,d) for f in X]))-origin for d in [0,1]],axis=1)
        W=scaled(N,Y)
        shuffle=scaled(N,r.permutation(Y))
        Q=rot(r.uniform(-np.pi,np.pi,(16,16)))
        frame=rel(scaled(apply(Q,N),apply(Q,Y)),change(W,Q))
        # Exact reverse-edge convention only for diagnostic holonomy
        def plaquette(F):
            a=np.roll(F[1],-1,0)@F[0];b=np.roll(F[0],-1,1)@F[1]
            return np.linalg.inv(b)@a
        h=plaquette(W);true=plaquette(M)
        strength=rel(true,np.broadcast_to(np.eye(2),h.shape))
        start=probes(1)[0];z=encode(start)-origin
        for route,actions in [('xy',[0]*4+[1]*4),('yx',[1]*4+[0]*4),('zigzag',[0,1]*4)]:
            target=path(M,start,actions)
            x,y,A,H,U,V=sample(r,1+target[...,0],target[...,1],0.)
            oracle=infer(x,y,w,B,8).mean(2)
            def forecast_error(q):
                assert q.shape==(16,16,2)
                u,v=rollout(A[1],H[1],w+(q@B)[:,:,None,:])
                return rel(np.stack([u,v]),np.stack([U,V]))
            rows.append([seed,kind,route,forecast_error(path(W,z,actions)+origin),forecast_error(path(shuffle,z,actions)+origin),forecast_error(path(np.broadcast_to(np.eye(2),M.shape),z,actions)+origin),forecast_error(oracle),frame,np.linalg.det(W).min(),strength,np.mean(np.abs(np.trace(h,axis1=-2,axis2=-1)-np.trace(true,axis1=-2,axis2=-1)))])
        if seed==1:np.savez('normalized_'+kind+'.npz',W=W,truth=M,holonomy=h,reference=true)
    return rows
if __name__=='__main__':save(experiment,'scaled_fixed','seed kind route learned shuffle identity privileged frame det_min curvature trace_mae')
