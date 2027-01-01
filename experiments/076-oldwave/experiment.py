import numpy as np, csv
from multiprocessing import Pool
N=16
LAGS=[0,1,2,3,4,6,8,12,16]
SPACE=[(0,0)]+[(dy,dx) for h in (1,2,4) for dy,dx in [(0,h),(0,-h),(h,0),(-h,0),(h,h),(h,-h),(-h,h),(-h,-h)]]
TRAIN=np.array([.1,.15,.225,.3])
def waves(seed,dt,count,speed=1,band=(1,3.4),length=44):
    r=np.random.default_rng(seed);y,x=np.indices((N,N))*2*np.pi/N
    ks=[(a,b) for a in range(-7,8) for b in range(-7,8) if band[0]<=np.hypot(a,b)<=band[1]]
    F=np.zeros((5,count,length,N,N))
    for _ in range(7):
        k,l=np.array(ks)[r.integers(len(ks),size=count)].T[:,:,None,None,None]
        q=k*k+l*l;omega=speed*np.sqrt(q)
        z=k*x+l*y-omega*np.arange(length)[None,:,None,None]*dt+r.uniform(0,2*np.pi,(count,1,1,1))
        h=np.cos(z)/np.sqrt(3.5);s=np.sin(z)/np.sqrt(3.5)
        F[0]+=h;F[1]+=omega*s;F[2]-=k*s;F[3]-=l*s;F[4]-=q*h
    return F
def taps(U,space):
    if space:return np.stack([np.roll(U,(-y,-x),axis=(-2,-1)) for y,x in SPACE],-1)
    return np.stack([np.roll(U,h,axis=1) for h in LAGS],-1)
def diffuse(a,n):
    z=a.copy()
    for step in range(n):
        z=.2*(z+sum(np.roll(z,j,k) for k in [0,1] for j in [-1,1]))
    return z
def stats(F,group,mixing=100):
    u,v,x,y,l=F
    spatial=group=='space'
    a=taps(v if group=='step' else u,spatial)
    b={'time':np.stack((v,np.roll(u,-1,1)),-1),'space':np.stack((x,y,l),-1),'step':(u-np.roll(u,1,1))[...,None]}[group]
    ab=np.concatenate([a,b],-1)[:,16:-1].reshape(-1,N,N,a.shape[-1]+b.shape[-1]).transpose(1,2,0,3)
    cov=ab.swapaxes(-1,-2)@ab/ab.shape[2]
    c=diffuse(cov,mixing);d=a.shape[-1]
    return c[...,:d,:d],c[...,:d,d:],np.diagonal(c[...,d:,d:],axis1=-2,axis2=-1)
def solve(stat,variance=0,limit=None):
    G,H,_=stat
    eye=np.eye(G.shape[-1])
    gram=G+(1e-6+variance)*eye
    if limit is None:return np.linalg.solve(gram,H)
    # greedy support selected at central site, shared by entire sheet
    W=np.zeros_like(H);a,b=G[N//2,N//2],H[N//2,N//2]
    for j in range(H.shape[-1]):
        idx=[]
        for step in range(limit):
            e=[]
            for i in range(len(b)):
                if i in idx:e.append(-np.inf);continue
                s=idx+[i];u=b[s,j]
                e.append(u@np.linalg.solve(a[np.ix_(s,s)]+np.eye(len(s))*(1e-6+variance),u))
            idx.append(int(np.argmax(e)))
        W[...,idx,j]=np.linalg.solve(gram[...,idx,:][...,:,idx],H[...,idx,j,None])[...,0]
    return W
def temporal(W,dt,mode):
    if mode=='fixed':return W[1]
    if mode=='nearest':return W[np.argmin(abs(TRAIN-dt))]
    if mode=='loggain':
        # infer a power of the clock for each filter gain, average unit directions
        n=np.maximum(1e-10,np.linalg.norm(W,axis=-2,keepdims=True))
        t=np.log(TRAIN);a=t-t.mean()
        slope=np.tensordot(a,np.log(n),axes=1)/(a@a)
        return (W/n).mean(0)*np.exp(np.log(n).mean(0)+slope*(np.log(dt)-t.mean()))
    z=np.log(TRAIN) if mode=='log' else TRAIN
    t=np.log(dt) if mode=='log' else dt
    k=np.clip(np.searchsorted(z,t)-1,0,len(z)-2)
    return W[k]+(W[k+1]-W[k])*(t-z[k])/(z[k+1]-z[k])
def apply(X,w):
    y=np.zeros((*X.shape,w.shape[-1]))
    offsets=SPACE if w.shape[-2]==len(SPACE) else LAGS
    for j,h in enumerate(offsets):
        if not w[...,j,:].any():continue
        z=np.roll(X,h,axis=1) if type(h)==int else np.roll(X,(-h[0],-h[1]),axis=(-2,-1))
        y+=z[...,None]*w[...,j,:]
    return np.moveaxis(y,-1,0)
def rel(a,b):return np.sqrt(np.sum((a-b)**2)/np.sum(b*b))
def evaluate(F,U,T,I,S,speed):
    u,v,x,y,l=F;sl=np.s_[:,32:-1]
    vel,nxt=apply(U,T)
    step=apply(v,I)[0];comp=apply(vel,I)[0]
    displacement=u[:,32:-1]-u[:,31:32]
    acc=apply(vel,T[...,:1])[0]
    gx,gy,lap=apply(U,S)
    div=apply(gx,S[...,:1])[0]+apply(gy,S[...,1:2])[0]
    return [rel(vel[sl],v[sl]),rel(np.cumsum(step[sl],1),displacement),rel(np.cumsum(comp[sl],1),displacement),rel(nxt[sl],u[:,33:]),rel(gx[sl],x[sl]),rel(gy[sl],y[sl]),rel(lap[sl],l[sl]),rel(div[sl],l[sl]),rel(acc[sl],lap[sl]),rel(acc[sl],speed**2*l[sl]),rel(U[sl],u[:,33:])]
def run(seed):
    statslist=[[],[],[]];sparse=[];local=[]
    for j,dt in enumerate(TRAIN):
        F=waves(seed*400+300+j,dt,2)
        for k,group in enumerate(['time','step','space']):
            a=stats(F,group);statslist[k].append(a)
            if k==2:continue
            if j==1:local.append(solve(stats(F,group,0)))
        if j==1:
            slocal=solve(stats(F,'space',0))
            S=solve(statslist[2][-1]);Ss=solve(statslist[2][-1],limit=9)
    W,J=[np.array([solve(a) for a in g]) for g in statslist[:2]]
    Ws,Js=[np.array([solve(a,limit=4) for a in g]) for g in statslist[:2]]
    rows=[]
    for scenario,dt,speed,band,noise in [('same',.15,1,(1,3.4),0),('inside',.185,1,(1,3.4),0),('short',.05,1,(1,3.4),0),('long',.4,1,(1,3.4),0),('speed',.15,1.5,(1,3.4),0),('detail',.15,1,(3.5,5.5),0),('noise',.15,1,(1,3.4),.02)]:
        F=waves(seed+7500,dt,2,speed,band,53);r=np.random.default_rng(30000+seed)
        U=F[0]+noise*r.normal(size=F[0].shape);U2=F[0]+noise*r.normal(size=F[0].shape)
        var=((U[:,:16]-U2[:,:16])**2).mean()/2
        models={m:(temporal(W,dt,m),temporal(J,dt,m),S) for m in ['fixed','nearest','linear','log','loggain']}
        models['sparse']=(temporal(Ws,dt,'log'),temporal(Js,dt,'log'),Ss)
        if dt==.15:
            models['local']=(*local,slocal)
            models['adaptive']=(solve(statslist[0][1],var),J[1],solve(statslist[2][1],var))
        for m,(T,I,sp) in models.items():
            rows.append([seed,scenario,m,dt,np.sqrt(var),*evaluate(F,U,T,I,sp,speed)])
    if seed==0:np.savez('operators.npz',W=W,J=J,S=S,Ws=Ws,Js=Js,Ss=Ss)
    return rows
if __name__=='__main__':
 with Pool(6) as p:rows=sum(p.map(run,range(12)),[])
 with open('results.csv','w') as f:
    w=csv.writer(f);w.writerow('seed scenario method dt estimated_noise rate integral reconstruction next gx gy lap divergence wave_disagreement acceleration persistence'.split());w.writerows(rows)
