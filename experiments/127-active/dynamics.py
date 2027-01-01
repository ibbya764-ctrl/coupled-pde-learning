import blind as b
from blind import *
def evolve(M,steps=160,beta=.8):
    A=M[:,:-1,:-1]+1e-7*np.eye(M.shape[-1]-1)
    scale=1.6/np.trace(A,axis1=1,axis2=2)[:,None]
    q=M[:,:-1,-1];w=np.zeros_like(q);v=0
    for _ in range(steps):
        v=beta*v+scale*(q-np.einsum('ijk,ik->ij',A,w))
        w=w+v
    return w
def prepare(f,rule):
    b.normal=rule
    R=b.alt(f,.25,1);T=b.resolve(f,R,cut=.65,sm=0)
    return R,T
def examples(f,R,T):
    H=filt(f,.65);G=filt(H,.85)
    return features(f[:,:-2],f[:,1:-1],H[:,1:-1],G[:,1:-1],R,T,'free'),f[:,2:]
def predict(v,R,T,w):
    x=v[:,2];y=v[:,3];h=filt(v[:,:3],.65)[:,-1];g=filt(filt(v[:,:3],.65),.85)[:,-1]
    for _ in range(12):
        h=.65*h+.35*y;g=.85*g+.15*h
        x,y=y,(features(x,y,h,g,R,T,'free')*w).sum(-1)
    return y
def run(seed):
    rng=np.random.default_rng(2500000+seed);tr,P=geometry(rng);Q=projector(((tr//8)//2)*4+(tr%8)//2)
    f,_=world(rng,P,Q,12,seed%2);v,u=world(rng,P,Q,12,seed%2)
    rows=[]
    for name,rule in [('solve',normal),('inertia',evolve),('long',lambda m:evolve(m,400,.9))]:
        R,T=prepare(f,rule)
        X,Y=examples(f,R,T)
        Z=np.concatenate([X,Y[...,None]],-1).reshape(-1,256,13)
        C=diffuse(np.einsum('tij,tik->ijk',Z,Z))
        for key,r in ([(name,rule),('plain',lambda m:evolve(m,160,0)),('short',lambda m:evolve(m,40))] if name=='inertia' else [(name,rule)]):
            w=r(C).reshape(16,16,12)
            rows.append([seed,key,err(predict(v,R,T,w),u[:,15]),fscore(R,P),fscore(T,Q),*w.mean((0,1))])
    return rows
header='seed method error child parent '+' '.join('w'+str(i) for i in range(12))
if __name__=='__main__':write('dynamics',header,run)
