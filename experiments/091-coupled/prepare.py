from lab import *
def evaluate(seed,limited=False):
    bank=np.load('procedures.npz')['run'+str(seed)]
    n=len(bank);results=[]
    for environment in ['regular','random','reversal']:
        rng=np.random.default_rng((67000 if limited else 65000)+seed)
        perm=rng.permutation(n)
        pos=0;counts=np.full((n,n),.1);prev=0
        for ep in range(96):
            change=environment=='reversal' and ep>=48
            proposed=(pos+(-1 if change else 1))%n
            pos=proposed if (rng.random()<.85 and environment!='random') else rng.integers(n)
            idx=perm[pos]
            f,u=make(rng,idx,1,15,noise=.02)
            f[:,2]+=rng.normal(0,.15,size=f[:,2].shape)
            prior=counts[prev]/counts[prev].sum()
            # Temporary candidate states, predicted before frame two is observed
            x,y=f[0,:2];h=.65*low(x)+.35*low(y)
            guess=step(x,y,h,bank)
            expected=prior@guess.reshape(n,-1)
            obs=f[0,2]
            mask=np.ones_like(obs,dtype=bool)
            if limited:
                mask[:]=False
                mask.flat[np.random.default_rng(92310+seed*100+ep).choice(obs.size,12,replace=False)]=True
            mse=((guess-obs)**2)[:,mask].mean(1)
            loglike=-(12 if limited else 32)*mse/(2*.15**2)
            post=np.log(prior)+loglike
            prob=np.exp(post-post.max());prob/=prob.sum()
            k=post.argmax();confidence=prob.max()
            top=prior.argmax()
            # Coefficients only: same selection as rehearsal, unmodified observed state.
            # No anticipation control: use flat prior for the decision and no state blending.
            cold=mse.argmin()
            modes={'flat':(cold,obs),'prior':(k,obs),'prelive':(k,.2*obs+.8*expected.reshape(obs.shape)),
                'corrected':(k,.2*obs+.8*np.tensordot(prob,guess,axes=1)),
                'flat_blend':(cold,.2*obs+.8*guess[cold]),'forced':(top,.2*obs+.8*guess[top])}
            eq=np.exp(loglike-loglike.max());eq/=eq.sum()
            modes['equal_soft']=(cold,.2*obs+.8*np.tensordot(eq,guess,axes=1))
            if limited:
                modes={name:(j,np.where(mask,g,(g-.2*obs)/.8)) for name,(j,g) in modes.items() if name not in ['flat','prior']}
            # No clean observation or ID used for decisions. Later noisy evidence identifies transition.
            inferred=replay(f[:,:10],bank).argmin()
            if ep>=48:
                for name,(j,g) in modes.items():
                    vis=f[:,:3].copy();vis[:,2]=g
                    pred=forecast(vis,bank[j])
                    results.append([seed,environment,ep,name,top==inferred,j==inferred,confidence,err(g,u[0,2]),err(pred,u[:,-1])])
            if ep>0:counts[prev,inferred]+=1
            prev=inferred
    return results
if __name__=='__main__':
 import sys
 limited='limited' in sys.argv
 with Pool(8) as pool:rows=sum(pool.starmap(evaluate,[(i,limited) for i in rngs]),[])
 with open('limited.csv' if limited else 'preparation.csv','w') as f:
    w=csv.writer(f);w.writerow('seed environment episode method expected selected confidence state error'.split());w.writerows(rows)
 for key in sorted(set(tuple([r[1],r[3]]) for r in rows)):
    a=np.array([r[4:] for r in rows if (r[1],r[3])==key])
    print(key,a.mean(0).round(4),np.round([a[a[:,0]==i,-1].mean() for i in [0,1]],4))
