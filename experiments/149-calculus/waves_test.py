from direct import *
dt=.25
def movie(r,n,c,ks,times):
    # Exact characteristic solutions, spatial grid spacing 1.
    t=np.array(times)[:,None,None,None,None]
    k=np.asarray(ks)[None,None,None,:,None]*np.pi/8
    phase=r.uniform(0,2*np.pi,(2,n,16,len(ks),1))
    x=np.arange(16)
    arg=k*(x-c[None,None,:,None,None]*t)+phase[0]
    arg2=k*(x+c[None,None,:,None,None]*t)+phase[1]
    a=np.cos(arg).sum(-2)/np.sqrt(len(ks));b=np.cos(arg2).sum(-2)/np.sqrt(len(ks))
    dy=((np.sin(arg)-np.sin(arg2))*k).sum(-2)/np.sqrt(len(ks))*c[:,None]
    return a+b,a-b,dy
def inputs(u,v):
    return np.stack([np.roll(f,j,-1) for f in [v,u] for j in [-2,-1,0,1,2]]+[np.roll(v,j,-2) for j in [-1,1]],-1)
def predict_rate(u,v,w):
    return (inputs(u,v)*w).sum(-1)
def measure(U,V,der,w):
    y=predict_rate(U[0],V[0],w)
    u,v=U[1],V[1];a,b=U[0],V[0]
    for _ in range(12):
        a,b,u,v=u,v,a+2*dt*predict_rate(u,v,w),b+2*dt*predict_rate(v,u,w)
    return err(y,der[0]),err(u,U[-1])
def run(seed):
    r=np.random.default_rng(10800000+seed);rows=[]
    y=np.arange(16);shift=r.integers(16)
    for name,c in [('flat',np.ones(16)),('smooth',1+.4*np.cos((y-shift)*np.pi/8)),('step',np.where((y-shift)%16<8,.6,1.4))]:
        U,V,_=movie(r,48,c,[1,2,3,4],[-dt,0,dt])
        X=inputs(U[1],V[1]);Y=(U[2]-U[0])/(2*dt)
        X+=r.normal(0,.006,X.shape);Y+=r.normal(0,.024,Y.shape)
        T=[movie(r,24,c,k,[0,dt,13*dt]) for k in [[1,2,3,4],[5,6]]]
        methods={}
        for d,label in [(0,'isolated'),(.015,'weak'),(.16,'coupled')]:
            w=plastic(X,Y,12,D=d)
            w=plastic(X,Y,2,mu=.06,D=d,w=w)
            methods[label]=w
            if d==0:methods['average']=w.mean((0,1))
        # Permute sites while keeping every example at its own site, undo at test time.
        p=r.permutation(256)
        xx=X.reshape(48,256,12)[:,p].reshape(X.shape);yy=Y.reshape(48,256)[:,p].reshape(Y.shape)
        w=plastic(xx,yy,12);w=plastic(xx,yy,2,mu=.06,w=w)
        methods['scramble']=w.reshape(256,12)[np.argsort(p)].reshape(16,16,12)
        ref=np.zeros((16,16,12));ref[...,1]=-c[:,None]/2;ref[...,3]=c[:,None]/2
        methods['central']=ref
        for label,w in methods.items():
            for band,data in zip(['familiar','short'],T):
                rate,forecast=measure(*data,w)
                rows.append([seed,name,label,band,rate,forecast])
            if seed==0:np.save(name+'_'+label+'.npy',w)
    return rows
if __name__=='__main__':write('waves','seed profile method band rate forecast',run)
