from pulse import *
eye=np.eye(16)
def load(v):
    C=edges(v)
    Q=.5*(C@T(C)+(T(C)@C)[nb[3]])
    return C,np.linalg.inv((eye+Q)*.5)
def update(V,F,rate,kind):
    P=T(V)@V
    h=T(V)@F
    u=P@h
    r=h-P@((P[nb[1]]+P[nb[3]])*.5@h)
    v=P@r
    d=(v@T(u)+u@T(v))*.5
    if kind=='scalar':d=np.eye(8)*np.trace(d,axis1=1,axis2=2)[:,None,None]/8
    return V+rate*(V@d)/(1+np.sum(u*u,axis=(1,2),keepdims=True))
def error(F,Y):
    return 100*np.linalg.norm(F-Y)/np.linalg.norm(Y)
def panel(s,k):
    _,test,*_=setup(s,True,k)
    test(43)
    x,y,r=test(33)
    ids=np.arange(8)*8+np.random.default_rng(s+822).integers(8,size=8)
    return ids,*[a[:,ids].transpose(1,2,0) for a in (x,y,r)]
def initial(W,ids,x):
    f=np.zeros((64,16,x.shape[2]))
    f[ids]=W[ids]@(T(W[ids])@x)
    return f
def probe(V,W,k,ids,x,y,r):
    f=initial(W,ids,x[:,:,1:])
    C,M=load(V)
    prev=f;f=.5*M@step(C,f)
    errors=[]
    for t in range(1,65):
        if t%8==0:errors.append(error(f[ids],(r if k and t%16 else y)[:,:,1:]))
        prev,f=f,M@step(C,f)-prev
    return np.mean(errors)
def run(s,k,mode,rate,shock,Tend=256):
    W=np.load(f'W_{s}_{k}_8.npy');V=W.copy()
    ids,x,y,r=panel(s,k)
    f=initial(W,ids,x[:,:,:1]);prev=None
    scale=np.random.default_rng(s+12000).uniform(.9,1.1,(64,1,1))
    rng=np.random.default_rng(s+21000)
    out=[];tests=[];trace=np.zeros_like(V)
    for t in range(Tend+1):
        if shock and t==64:V*=scale
        if t in [0,64,128,256]:tests.append(probe(V,W,k,ids,x,y,r))
        if t and t%8==0:
            z=f[ids];target=(r if k and t%16 else y)[:,:,:1]
            out.append([s,k,mode,rate,shock,t,error(z,target),np.linalg.norm(f),np.linalg.norm(V-W)/np.linalg.norm(W)])
        if t==Tend:break
        C,M=load(V)
        nxt=M@step(C,f)
        if mode!='frozen':
            g=f if mode!='random' else rng.normal(size=f.shape)
            delta=update(V,g,rate,mode)-V
            if mode.startswith("slow"):
                trace+=.04*(delta-trace)
                delta=trace
            V+=delta
        prev,f=f,nxt*.5 if prev is None else nxt-prev
        assert np.isfinite(f).all()
    return out,[s,k,mode,rate,shock,*tests]
if __name__=='__main__':
    for m,lr in [('frozen',0),('live',.02),('live',.1),('live',.25),('live',.5),('random',.02)]:
        rows,test=run(1201,1,m,lr,True)
        print(m,lr,np.array(test[5:]).round(2),np.array([r[6] for r in rows]).reshape(4,8).mean(1).round(2),rows[-1][7])
