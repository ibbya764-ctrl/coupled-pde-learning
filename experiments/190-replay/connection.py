import numpy as np,csv
def rot(t):
    c,s=np.cos(t),np.sin(t)
    return np.stack([c,-s,s,c],-1).reshape(t.shape+(2,2))
def T(a):return a.swapaxes(-1,-2)
def apply(M,f):return (M@f[...,None])[...,0]
def step(M,f,j):return np.roll(apply(M[j],f),1,j)
def path(M,f,actions):
    for j in actions:f=step(M,f,j)
    return f
def change(M,Q):
    return np.stack([np.roll(Q,-1,j)@M[j]@T(Q) for j in [0,1]])
def rel(x,y):return np.linalg.norm(x-y)/np.linalg.norm(y)
def train(X,Y):
    W=np.zeros((2,16,16,2,2))
    for k,(a,b) in enumerate(zip(X,Y)):
        for j in [0,1]:
            err=np.roll(b[j],-1,j)-apply(W[j],a)
            W[j]+=(2/(k+5))*err[...,None]*a[...,None,:]
    return W
def run(seed):
    r=np.random.default_rng(1790000+seed)
    def frame():return rot(r.uniform(-np.pi,np.pi,(16,16)))
    rows=[]
    i,j=np.indices((16,16));omega=2*np.pi/16
    for kind in ['flat','curved']:
        angles=np.zeros((2,16,16))
        if kind=='curved':angles[1]=.42*np.sin(i*omega+r.uniform(0,6.28))
        truth=change(rot(angles),frame())
        X=r.normal(size=(128,16,16,2))
        Y=np.stack([np.stack([step(truth,x,j) for j in [0,1]]) for x in X])
        Y+=r.normal(0,.02,Y.shape)
        N=X+r.normal(0,.02,X.shape)
        Q=frame()
        W=train(N,Y)
        Wq=train(apply(Q,N),apply(Q,Y))
        x=r.normal(size=(16,16,2))
        A=[0]*4+[1]*4;B=A[::-1]
        def split(W):return path(W,x,A)-path(W,x,B)
        signal=np.linalg.norm(split(truth))/np.linalg.norm(x)
        for name,F in [('field',W),('shuffle',train(N,r.permutation(Y))),('zero_twist',np.broadcast_to(np.eye(2),W.shape))]:
            # Opposite paths with common endpoints. Transposes used only for diagnostic.
            a=path(F,x,A)
            for d in B[::-1]:a=apply(T(F[d]),np.roll(a,-1,d))
            rows.append([seed,kind,name,rel(step(F,x,0),step(truth,x,0)),rel(path(F,x,A),path(truth,x,A)),signal,np.linalg.norm(split(F)-split(truth))/np.linalg.norm(x),rel(a,x),rel(T(F)@F,np.broadcast_to(np.eye(2),F.shape)),rel(Wq,change(W,Q))])
        if seed==1:np.savez(kind+'.npz',learned=W,truth=truth)
    return rows
if __name__=='__main__':
    with open('connection.csv','w') as f:
        writer=csv.writer(f);writer.writerow('seed kind method step eight true_split split_error return_change orth_error frame_error'.split())
        for i in range(1,17):writer.writerows(run(i))
