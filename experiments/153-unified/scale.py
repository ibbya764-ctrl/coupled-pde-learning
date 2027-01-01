from stream import *
from scipy.signal import resample
def simulate(u,v,w,scale,method):
    if scale>1:
        if method=='fourier':
            u,v=[resample(a,16*scale,axis=-1) for a in [u,v]]
        else:
            def interp(a):
                return np.stack([a+(np.roll(a,-1,-1)-a)*j/scale for j in range(scale)],-1).reshape(*a.shape[:-1],-1)
            u,v=interp(u),interp(v)
        w=np.repeat(w,scale,axis=1)
    def rates(x,y):return dt*predict_rate(x,y,w),dt*predict_rate(y,x,w)
    # Midpoint start from the same single state for all methods
    a,b=rates(u,v);p,q=rates(u+a/2,v+b/2)
    prev,old=u,v;u,v=u+p,v+q
    for _ in range(12*scale-1):
        a,b=rates(u,v);prev,old,u,v=u,v,prev+2*a,old+2*b
    return u[...,::scale],v[...,::scale]
def trial(seed):
    rng=np.random.default_rng(12650000+seed)
    c=np.where((np.arange(16)+rng.integers(16))%16<8,.65,1.35)
    X,Y,*_=data(rng,c,280);model=Field('full')
    for x,y in zip(X,Y):model.step(x,y)
    out=[]
    for name,k in [('seen',[1,2,3,4]),('short',[5,6]),('highest',[7])]:
        U,V,_=movie(rng,8,c,k,[0,3])
        u=U[0]+rng.normal(0,.003,U[0].shape);v=V[0]+rng.normal(0,.003,V[0].shape)
        for s,method in [(1,'native'),(2,'linear'),(2,'fourier'),(3,'fourier')]:
            a,b=simulate(u,v,model.w,s,method)
            out.append([seed,name,s,method,err(np.stack([a,b]),np.stack([U[1],V[1]]))])
    return out
if __name__=='__main__':save(trial,'scale','seed band scale method error',range(16))
