from experiment import *
def pool_stats(group,p,ids):
    g=sum(group[j][0]*TRAIN[j]**(2*p) for j in ids)
    h=sum(group[j][1]*TRAIN[j]**p for j in ids)
    return g,h,None
def score(pair,w):
    g,h,q=pair
    return (q-2*(h*w).sum(-2)+(w*(g@w)).sum(-2)).mean((0,1))/q.mean((0,1))
def choose(group):
    # clock response library, fitted without naming the operation
    light=[tuple(np.mean(x,(0,1),keepdims=True) for x in item) for item in group]
    powers=np.linspace(-2,2,81)
    scores=[]
    for p in powers:
        loss=0
        for j in range(4):
            W=solve(pool_stats(light,p,[k for k in range(4) if k!=j]))*TRAIN[j]**p
            loss=loss+score(light[j],W)
        scores.append(loss)
    best=powers[np.argmin(scores,axis=0)]
    W=np.stack([solve(pool_stats(group,p,range(4)))[...,i] for i,p in enumerate(best)],axis=-1)
    return W,best
def learn(seed):
    groups=[[],[],[]]
    for j,dt in enumerate(TRAIN):
        F=waves(seed*400+300+j,dt,2)
        for k,s in enumerate(['time','step','space']):groups[k].append(stats(F,s))
    T,p=choose(groups[0]);I,q=choose(groups[1])
    S=solve(pool_stats(groups[2],0,range(4)))
    return T,p,I,q,S,groups
def run2(seed):
    T,p,I,q,S,G=learn(seed)
    if seed==0:np.savez('shared.npz',T=T,p=p,I=I,q=q,S=S)
    rows=[]
    for scenario,dt,speed,band,noise in [('same',.15,1,(1,3.4),0),('inside',.185,1,(1,3.4),0),('short',.05,1,(1,3.4),0),('long',.4,1,(1,3.4),0),('speed',.15,1.5,(1,3.4),0),('detail',.15,1,(3.5,5.5),0),('noise',.15,1,(1,3.4),.02)]:
        F=waves(seed+7500,dt,2,speed,band,53);r=np.random.default_rng(30000+seed)
        U=F[0]+noise*r.normal(size=F[0].shape)
        models={'shared':(T*dt**p,I*dt**q,S),'blind':(T*.15**p,I*.15**q,S)}
        for m,(t,i,s) in models.items():
            rows.append([seed,scenario,m,*p,*q,*evaluate(F,U,t,i,s,speed)])
    return rows
if __name__=='__main__':
 with Pool(6) as pool:rows=sum(pool.map(run2,range(12)),[])
 with open('shared.csv','w') as f:
    w=csv.writer(f);w.writerow('seed scenario method rate_power next_power integral_power rate integral reconstruction next gx gy lap divergence wave_disagreement acceleration persistence'.split());w.writerows(rows)
 for key in sorted(set(tuple(r[1:3]) for r in rows)):
    a=np.array([r[3:] for r in rows if tuple(r[1:3])==key])
    print(key,a.mean(0).round(5))
 print(np.unique(np.array([r[3:6] for r in rows]),axis=0))
