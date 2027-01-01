from stream import *
def lap(u):
    v=u.reshape(len(u),16,16,-1)
    return (sum(np.roll(v,d,axis=a) for a in [1,2] for d in [-1,1])-4*v).reshape(u.shape)
def relation(x,y,mode='field',n=36):
    x=x/.14;y=y/.14
    F=np.zeros((*x.shape,2))
    for _ in range(n):
        update=.28*(y-action(F,x))[...,None]*x[...,None,:]/(.5+(x*x).sum(-1)[...,None,None])
        if mode=='global':F+=update.mean(1,keepdims=True)
        elif mode=='alone':F+=update
        else:F+=update+.13*lap(F)
    return F
def features(a,b):
    return (a.reshape(*a.shape[:-2],4,1)*b.reshape(*b.shape[:-2],1,4)).reshape(*a.shape[:-2],16)
def combine(C,a,b):
    return (features(a,b)[...,None,:]@C)[...,0,:].reshape(*a.shape)
def slow(M,L,mode,epochs=1):
    # One pass of local prediction error on the independently inferred lag-two fields
    C=np.zeros((256,16,4))
    X=features(M[:N-1],M[1:N]);Y=L[:N-1].reshape(N-1,256,4)
    if mode=='scramble':Y=np.roll(Y,13,axis=0)
    for _ in range(epochs):
        for x,y in zip(X,Y):
            e=y-(x[:,None,:]@C)[:,0]
            update=(.7/(.1+(x*x).sum(1)))[:,None,None]*x[:,:,None]*e[:,None,:]
            C+=update+.11*lap(C[None])[0]
    return C
def run(seed):
    rows=[]
    m=np.load(f'model{seed}.npz')
    for kind in ['shared','mixed']:
        d=np.load(f'{kind}{seed}.npz')
        z=d['z'];origin=d['origin']
        M=relation(z[:-1],z[1:]);L=relation(z[:-2],z[2:])
        C=slow(M,L,'normal');bad=slow(M,L,'scramble');replay=slow(M,L,'normal',5)
        r=np.random.default_rng(223000+seed)
        # Non-neighbouring actions in the later part of the stream
        i=np.arange(N,N+16);j=i+16
        A=d['A'][i][:,d['region']];B=d['A'][j][:,d['region']]
        ang=r.uniform(-np.pi,np.pi,(16,256))
        V=np.stack([np.cos(ang),np.sin(ang)],-1)*.108
        def samplev(v):return sample(r,1+v[...,0].reshape(-1,16),v[...,1].reshape(-1,16),.003)
        def encode(v):
            X,Y,*_=samplev(v)
            return infer(X,Y,m['w'],m['B'],8).mean(2).reshape(v.shape)-origin
        v=encode(V)
        for task,T,methods in [
            ('transfer',action(A,V),dict(persist=v,local=action(relation(z[i],z[i+1],'alone'),v),field=action(M[i],v),global_fit=action(relation(z[i],z[i+1],'global'),v),wrong_time=action(M[j],v))),
            ('compose',action(B,action(A,V)),dict(sequential=action(M[j],action(M[i],v)),learnt=action(combine(C,M[i],M[j]),v),replay=action(combine(replay,M[i],M[j]),v),reverse=action(combine(C,M[j],M[i]),v),scramble=action(combine(bad,M[i],M[j]),v)))]:
            sensed=encode(T);methods['sensor']=sensed
            _,_,a,b,u,w=samplev(T)
            for name,p in methods.items():
                coeff=m['w']+((p+origin).reshape(-1,16,2)[:,:,None,:]@m['B'])
                pred=rollout(a[1,:16],b[1,:16],coeff[:16])
                wave=err(np.stack(pred),np.stack([u[:16],w[:16]]))
                rows.append([seed,kind,task,name,err(p,sensed),wave])
    return rows
if __name__=='__main__':save(run,'scores','seed kind task mode state wave')
