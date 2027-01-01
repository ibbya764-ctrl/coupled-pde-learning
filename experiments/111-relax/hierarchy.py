from local import *
def simulate(rng,P,Q,n,k=1,dt=1.,noise=.006):
    x,y=waves(int(rng.integers(2**30)),.15,n,1,1*(1,6),2)[0].transpose(1,0,2,3)
    h=x;g=x;arr=[x,y]
    for j in range(22):
        h=.65**dt*h+(1-.65**dt)*y
        g=.85**dt*g+(1-.85**dt)*h
        dx,dy=spatial(y)
        x,y=y,y+.87*(y-x)+.21*dx+.14*dy+.16*(pool(h,P)-y)+k*.105*(pool(g,Q)-y)
        arr.append(y)
    u=np.stack(arr,1)
    return u+rng.normal(0,noise,u.shape),u
def filt(x,r):
    a=x[:,0];arr=[a]
    for j in range(1,x.shape[1]):
        a=r*a+(1-r)*x[:,j];arr.append(a)
    return np.stack(arr,1)
def desc(f):
    y=f[:,1:-1]
    return np.stack([y-f[:,:-2],*spatial(y),-y],-1).reshape(-1,4),(f[:,2:]-y).ravel()
def parent(f,R):
    z,y=desc(f)
    z=np.c_[z,pool(trace(f)[:,1:-1],R).ravel()]
    w=np.linalg.lstsq(z,y,rcond=None)[0]
    residual=(y-z@w).reshape(-1,256)@R
    M=links(residual,.58)
    return conduct(M,72)
def operators(f,matrices,depth):
    Z,t=desc(f)
    features=[];names=[]
    for d in range(depth+1):
        for rates in itertools.combinations_with_replacement([.35,.65,.85],d):
            h=f
            for r in rates:h=filt(h,r)
            for m,R in enumerate(matrices):
                if not d and m==0:continue
                features.append(pool(h[:,1:-1],R).ravel());names.append((rates,m))
    return np.column_stack([Z,*features]),t,names
def build(f,matrices,depth):
    # Forward search, score every extension on validation movies
    Z,t,ops=operators(f,matrices,depth)
    cut=(len(f)-2)*22*256
    A=Z[:cut];B=Z[cut:];G=A.T@A;H=B.T@B;p=A.T@t[:cut];q=B.T@t[cut:];s=t[cut:]@t[cut:]
    def loss(idx):
        w=np.linalg.solve(G[np.ix_(idx,idx)]+1e-6*np.eye(len(idx)),p[idx])
        return s-2*q[idx]@w+w@H[np.ix_(idx,idx)]@w
    use=list(range(4))
    for _ in range(3):
        c,d=min((loss(use+[j]),j) for j in range(4,len(Z[0])) if j not in use)
        if c>.995*loss(use):break
        use.append(d)
    w=np.linalg.lstsq(Z[:,use],t,rcond=None)[0]
    return w,[ops[j-4] for j in use[4:]]
def rollout(g,matrices,model,dt=1.):
    w,ops=model; arr=list(g[:,:4].transpose(1,0,2,3))
    memory=[[arr[0] for r in rates] for rates,m in ops]
    for j in range(1,15):
        x,y=arr[j-1:j+1]
        vals=[]
        for d,(rates,m) in enumerate(ops):
            h=y
            for i,r in enumerate(rates):
                h=r**dt*memory[d][i]+(1-r**dt)*h;memory[d][i]=h
            vals.append(pool(h,matrices[m]))
        if j>=3:
            terms=[y-x,*spatial(y),-y,*vals]
            arr.append(y+sum(c*v for c,v in zip(w,terms)))
    return arr[-1]
def exp(seed):
    rng=np.random.default_rng(seed+129000);tr,P=geometry(rng)
    group=((tr//8)//2)*4+(tr%8)//2;Q=projector(group)
    rows=[];I=np.eye(256)
    for k in [1,0]:
        f,_=simulate(rng,P,Q,12,k)
        R=learn(f)[0];T=parent(f,R)
        if seed==0 and k:np.savez('levels.npz',P=P,Q=Q,R=R,T=T,tr=tr,group=group)
        models={}
        for name,mats,depth in [('one',[I,R],2),('shallow',[I,R,T],1),('two',[I,R,T],2),('known',[I,P,Q],2),('shuffled',[I,R,np.roll(T,(5,5),(0,1))],2)]:
            models[name]=(mats,build(f,mats,depth))
        for dt in ([1.,.5,2.] if k else [1.]):
            g,u=simulate(rng,P,Q,4,k,dt)
            for name,(mats,model) in models.items():
                for adjust in ([0,1] if dt!=1 else [0]):
                    pred=rollout(g,mats,model,dt if adjust else 1.)
                    rows.append([seed,k,name,dt,adjust,fscore(R,P),fscore(T,Q),any(m==2 for r,m in model[1]),any(len(r)==2 for r,m in model[1]),err(pred,u[:,15])])
    return rows
if __name__=='__main__':
 with Pool(6) as p:save('levels','seed active method dt adjust child_f1 parent_f1 second_used deep_used error',sum(p.map(exp,rngs),[]),5)
