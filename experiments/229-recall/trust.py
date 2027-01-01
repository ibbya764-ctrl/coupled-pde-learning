from report import *
def assess(seed):
    d=np.load(f'mixed{seed}.npz');z=d['z'];change=d['change'][:,d['region']]
    P=np.load(f'prediction{seed}.npz')['P']
    forecast=.5*(P[0]+P[2])
    rates=np.array([1,.5,.25,.125,.0625,.03125])[:,None]
    trace=np.zeros((6,256));coef=np.zeros(7);constant=0.
    scales=[];fields=[]
    for t,p in enumerate(forecast):
        f=np.vstack([np.ones(256),trace])
        g=np.clip(1+coef@f,0,1.4)
        scales.append(g);fields.append([p,p*(1+constant),p*g[:,None]])
        # Only after prediction, reveal the next observation.
        y=z[t+1]
        power=(p*p).sum(-1)
        reward=(p*y).sum(-1)
        coef+=.15*(f@(reward-power*g))/(.001+power.sum())
        constant+=.15*(reward-power*(1+constant)).sum()/(.001+power.sum())
        loss=smooth((((p-y)**2).sum(1)/.14**2)[None])[0]
        trace+=rates*(loss/(loss+.2)-trace)
    pred=np.array(fields)
    use=np.arange(len(change))>=64
    Y=change[use].ravel()
    result=[]
    for j,name in enumerate(['blend','scalar','traces']):
        score=err2(pred[use,j],z[1:][use])
        result.append([seed,name,score])
    g=np.array(scales)
    np.savez(f'trust{seed}.npz',g=g)
    return [seed,*[a[2] for a in result],auc(-g[use].ravel(),Y),g[use][change[use]].mean(),g[use][~change[use]].mean()]
def err2(x,y):return np.linalg.norm(x-y)/np.linalg.norm(y)
if __name__=='__main__':
    a=np.array([assess(s) for s in range(1,17)])
    print(a.mean(0));np.savetxt('trust.csv',a,delimiter=',',header='seed,blend,scalar,traces,auc,change_gain,other_gain',comments='')
