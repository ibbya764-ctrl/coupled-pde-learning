from stream import *
from scipy.signal import resample
def simulate(u,v,w,scale,method,horizon=12):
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
    for _ in range(horizon*scale-1):
        a,b=rates(u,v);prev,old,u,v=u,v,prev+2*a,old+2*b
    return u[...,::scale],v[...,::scale]
def trial(seed):
    rng=np.random.default_rng(12930000+seed)
    c=np.where((np.arange(16)+rng.integers(16))%16<8,.65,1.35)
    X,Y,*_=data(rng,c,280);model=Field('full')
    for x,y in zip(X,Y):model.step(x,y)
    out=[]
    for name,k in [('seen',[1,2,3,4]),('short',[5,6]),('highest',[7]),('mixed',[1,2,5,7])]:
        U,V,_=movie(rng,8,c,k,[0,dt,3+dt])
        u,v=[z[:2]+rng.normal(0,.003,z[:2].shape) for z in [U,V]]
        losses=[];pred=[]
        for scale in [1,2,3]:
            a,b=simulate(u[0],v[0],model.w,scale,'fourier',1)
            losses.append(((a-u[1])**2+(b-v[1])**2).sum((1,2)))
            pred.append(np.stack(simulate(u[1],v[1],model.w,scale,'fourier'),axis=1))
        ix=np.argmin(losses,axis=0);target=np.stack([U[-1],V[-1]],axis=1)
        for i,z in enumerate(pred+[np.stack(pred)[ix,np.arange(len(ix))]]):
            out.append([seed,name,i+1,err(z,target),ix.mean()+1])
    return out
if __name__=='__main__':save(trial,'choose','seed band method error avg_scale',range(16))
