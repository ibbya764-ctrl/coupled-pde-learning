from local import *
def trial_adaptive(seed):
    rng=np.random.default_rng(510001+seed)
    truth,P=geometry(rng)
    train=[generate(rng,i,10,P)[0] for i in train_ids]
    regions=[learn(f) for f in train]
    R=max(regions,key=lambda a:a[1].sum())[0]
    W,size=assemble(np.stack([store(f,R) for f in train]));n=len(W)
    rows=[]
    for env in ['regular','random','reversal']:
        rng=np.random.default_rng(550000+seed)
        perm=rng.permutation(12);pos=0;prev=0
        decay=np.array([1,.98,.93,.8])
        counts=np.zeros((4,n,n));scores=np.zeros(5)
        for ep in range(96):
            proposal=(pos+(-1 if env=='reversal' and ep>=48 else 1))%12
            regular=rng.random()<.85 and env!='random'
            random_pos=rng.integers(12);pos=proposal if regular else random_pos
            f,u=generate(rng,perm[pos],1,P)
            f[:,2]+=rng.normal(0,.15,f[:,2].shape)
            mask=rng.choice(256,12,replace=False)
            prior=counts[:,prev]+.1
            prior=np.vstack([np.full(n,1/n),prior/prior.sum(1,keepdims=True)])
            mix=np.exp(scores-scores.max());mix/=mix.sum()
            # predict before looking at the third frame
            x,y=f[0,:2];h=.65*x+.35*y
            guess=step2(x,y,h,W,R)
            if ep>=48:
                z=f[0,2].ravel()[mask]
                loglik=-.5*((guess.reshape(n,256)[:,mask]-z)**2).sum(1)/.15**2
                candidates=[]
                for p in [prior[0],prior[1],mix@prior]:
                    a=np.log(p)+loglik
                    prob=np.exp(a-a.max());prob/=prob.sum()
                    g=np.tensordot(prob,guess,axes=1)
                    g.flat[mask]=.8*g.flat[mask]+.2*z
                    candidates.append((a.argmax(),g))
                B=W[[j for j,v in candidates]]
                y=np.stack([v for j,v in candidates]);x=f[0,1]
                for _ in range(12):
                    h=.65*h+.35*y
                    x,y=y,step2(x,y,h,B,R)
                for j,name in enumerate(['flat','persistent','adaptive']):
                    rows.append([seed,env,ep,name,fscore(R,P),n,mix[0],err(y[j],u[0,14])])
            # Only after forecasts, use noisy past frames to identify the previous event
            observed=apply_bank(f[:,:10],W,R)[1]
            if ep:
                scores=.94*scores+np.log(prior[:,observed])
                counts*=decay[:,None,None]
                counts[:,prev,observed]+=1
            prev=observed
    return rows
if __name__=='__main__':
 with Pool(8) as p:rows=sum(p.map(trial_adaptive,rngs),[])
 with open('anticipate.csv','w') as f:
    w=csv.writer(f);w.writerow('seed environment episode model f1 size flat_weight error'.split());w.writerows(rows)
 for key in sorted(set((r[1],r[3]) for r in rows)):
    z=np.array([r[4:] for r in rows if (r[1],r[3])==key])
    print(key,z.mean(0).round(5))
