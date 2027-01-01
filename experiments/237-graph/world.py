from physical import *
N=160
def action(M,x):return (M@x[...,None])[...,0]
def generate(seed,frames=False):
    r=np.random.default_rng(229000+seed)
    m=np.load(f'model{seed}.npz')
    X,Y,*_=sample(r,np.ones((8,16)),np.zeros((8,16)),.003)
    origin=infer(X,Y,m['w'],m['B'],8).mean((0,1,2))
    def make(kind):
        t=r.uniform(-np.pi,np.pi, (N+32,2))
        c,s=np.cos(t),np.sin(t)
        A=np.stack([c,-s,s,c],-1).reshape(*t.shape,2,2)
        A[...,1]*=r.choice([-1,1],t.shape)[...,None]
        change=np.zeros(t.shape,bool)
        ids=np.zeros_like(t,int)
        visit=ids.copy();gap=ids.copy();age=ids.copy()
        for j in range(2):
            start=0; history=[]; bank=A[:,j].copy()
            while start<len(t):
                size=int(r.integers(6,11))
                ep=len(history)
                pool=list(set(range(6))-set(history[-3:]))
                key=ep if ep<6 or r.random()<.32 else int(r.choice(pool))
                sl=slice(start,start+size)
                change[start,j]=True
                ids[sl,j]=key;visit[sl,j]=history.count(key)+1
                if key in history:gap[sl,j]=history[::-1].index(key)
                age[sl,j]=np.arange(len(age[sl,j]))
                A[sl,j]=bank[key]
                history.append(key);start+=size
        region=((np.arange(256)//16-seed)%16>=8).astype(int) if kind=='mixed' else np.zeros(256,int)
        a=r.uniform(-np.pi,np.pi,256)
        states=[np.stack([np.cos(a),np.sin(a)],-1)*r.uniform(.09,.17,(256,1))]
        for B in A:states.append(action(B[region],states[-1]))
        # 3 frames per interval with the same two travelling waves throughout.
        S=np.array(states)
        v1=S[...,1]+1+S[...,0];v2=S[...,1]-1-S[...,0]
        def wave(v):
            phase=r.uniform(0,2*np.pi,(1,1,256,4,1))
            start=(np.cumsum(v,axis=0)-v)*3*dt
            shift=start[None]+v[None]*np.arange(3)[:,None,None]*dt
            return np.cos(np.arange(1,5)[:,None]*np.pi/8*(np.arange(16)-shift[...,None,None])+phase).sum(-2)/2
        l=wave(v1);h=wave(v2)
        a,b=[(f+r.normal(0,.016,f.shape)).reshape(3,-1,16,16) for f in [l+h,l-h]]
        if frames:return S,a[2],b[2],(l+h)[2],(l-h)[2]
        x=np.stack([inputs(a[1],b[1]),inputs(b[1],a[1])],-2)
        y=np.stack([(a[2]-a[0])/(2*dt),(b[2]-b[0])/(2*dt)],-1)
        z=np.concatenate([infer(i,j,m['w'],m['B'],8).mean(2) for i,j in zip(np.array_split(x,24),np.array_split(y,24))]).reshape(S.shape)-origin
        np.savez(f'{kind}{seed}.npz',z=z,ids=ids,visit=visit,gap=gap,age=age,change=change,S=S,A=A,region=region,origin=origin)
    return make('mixed')
if __name__=='__main__':
    with Pool(3) as pool:pool.map(generate,range(1,17))
