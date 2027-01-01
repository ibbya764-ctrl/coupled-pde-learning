from refine import *
def generate(rng,idx,n,P):
    i,j,k=worlds[idx];r=[.94,.77][i]
    dx,dy=[(.19,.19),(.31,.085),(.085,.31)][j]
    x,y=waves(int(rng.integers(2**30)),.15,n,1,(1,5),2)[0].transpose(1,0,2,3)
    h=x;arr=[x,y]
    for _ in range(22):
        h=.65*h+.35*y
        a,b=spatial(y)
        x,y=y,y+r*(y-x)+dx*a+dy*b+.15*k*(pool(h,P)-y)
        arr.append(y)
    u=np.stack(arr,1)
    return u+rng.normal(0,.012,u.shape),u
def store(F,P):
    y=F[:,1:-1];x=F[:,:-2]
    Z=library(x,y,low(y));Z[...,3]=pool(trace(F)[:,1:-1],P)-y
    X=Z.reshape(-1,7);Y=(F[:,2:]-y).ravel()
    idx=list(range(7))
    while True:
        A=X[:,idx]
        w=np.linalg.solve(A.T@A+.0001*len(A)*np.eye(len(idx)),A.T@Y)
        if min(abs(w))>.022 or len(idx)==1:break
        idx.pop(int(np.argmin(abs(w))))
    v=np.zeros(7);v[idx]=w
    return v
def step2(x,y,h,w,P):
    Z=library(x,y,low(y));Z[...,3]=pool(h,P)-y
    return y+(Z*w[...,None,None,:]).sum(-1)
def apply_bank(f,W,P):
    x,y=f[0,:2]
    h=.65*x+.35*y
    guess=step2(x,y,h,W,P)
    loss=((guess-f[0,2])**2).mean((1,2))
    x,y=y,guess
    for t in range(3,10):
        h=.65*h+.35*y
        x,y=y,step2(x,y,h,W,P)
        loss+=((y-f[0,t])**2).mean((1,2))
    return guess,loss.argmin()
def joint(seed):
    rng=np.random.default_rng(370001+seed)
    anchors=np.indices((8,8)).reshape(2,-1).T*2+.5+rng.uniform(-.85,.85,(64,2))
    delta=(np.indices((16,16)).reshape(2,-1).T[:,None]-anchors+8)%16-8
    truth=(delta**2).sum(2).argmin(1);P=projector(truth)
    train=[generate(rng,i,10,P)[0] for i in train_ids]
    # infer from the training clip with the largest residual correlation
    regions=[shared_motion(f) for f in train]
    select=np.argmax([np.max(a-np.eye(256),1).mean() for l,a in regions])
    labels=regions[select][0];R=projector(labels)
    pred=np.triu(R>0,1);actual=np.triu(P>0,1)
    f1=2*(pred&actual).sum()/(pred.sum()+actual.sum())
    if seed==0:np.savez('map.npz',truth=truth,labels=labels)
    W,size=assemble(np.stack([store(f,R) for f in train]))
    rows=[];n=len(W)
    for env in ['regular','random','reversal']:
        rng=np.random.default_rng(420000+seed)
        perm=rng.permutation(12);risk=np.zeros(3);pos=0;counts=np.full((n,n),.1);prev=0
        for ep in range(96):
            proposal=(pos+(-1 if env=='reversal' and ep>=48 else 1))%12
            regular=rng.random()<.85 and env!='random'
            random_pos=rng.integers(12);pos=proposal if regular else random_pos
            idx=perm[pos]
            f,u=generate(rng,idx,1,P)
            f[:,2]+=rng.normal(0,.15,f[:,2].shape)
            mask=rng.choice(256,12,replace=False)
            guess,inferred=apply_bank(f,W,R)
            prior=counts[prev]/counts[prev].sum()
            if ep>=1:
                z=f[0,2].ravel()[mask]
                loglik=-.5*((guess.reshape(n,256)[:,mask]-z)**2).sum(1)/.15**2
                candidates=[];models=['flat','habit','gated','forced']
                # confidence from the entropy of learned transition counts
                trust=1+np.sum(prior*np.log(prior))/np.log(n)
                for strength in [0,1,trust,None]:
                    scores=np.log(prior) if strength is None else loglik+strength*np.log(prior)
                    prob=np.exp(scores-scores.max());prob/=prob.sum()
                    y=np.tensordot(prob,guess,axes=1)
                    y.flat[mask]=.8*y.flat[mask]+.2*z
                    candidates.append((scores.argmax(),y))
                B=W[[i for i,g in candidates]]
                x=f[0,1];y=np.stack([g for i,g in candidates]);h=.65*f[0,0]+.35*x
                choice=int(np.argmin(risk))
                for tick in range(12):
                    h=.65*h+.35*y
                    x,y=y,step2(x,y,h,B,R)
                    if tick==6:
                        # Observe noisy frame 9 only for updating the next episode
                        loss=np.linalg.norm((y[:3]-f[0,9]).reshape(3,-1),axis=1)/np.linalg.norm(f[0,9])
                if ep>=48:
                    for j,name in list(enumerate(models))+[(choice,'feedback')]:
                        rows.append([seed,env,ep,name,f1,n,trust,prior.argmax()==inferred,err(y[j],u[0,14])])
                risk=.85*risk+loss
            if ep>0:counts[prev,inferred]+=1
            prev=inferred
    return rows
if __name__=='__main__':
 with Pool(6) as p:rows=sum(p.map(joint,rngs),[])
 with open('joint.csv','w') as f:
    w=csv.writer(f);w.writerow('seed environment episode method f1 bank trust expected error'.split());w.writerows(rows)
 for key in sorted(set((r[1],r[3]) for r in rows)):
    z=np.array([r[4:] for r in rows if (r[1],r[3])==key])
    print(key,z.mean(0).round(5),z[:,-1].max())
