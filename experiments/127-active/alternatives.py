from ring import *
from itertools import combinations
def build():
    times=[8,16,48]
    def probe(*cuts):
        e=np.ones(N)
        for j,w in cuts:e[j]=w
        U=np.eye(N);res=[]
        for t in range(1,49):
            f=.23*e*(np.roll(U,-1,axis=1)-U);U+=f-np.roll(f,1,axis=1)
            if t in times:res.append(U.diagonal().copy())
        return np.concatenate(res)
    values=[probe(),probe((0,0)),probe((0,.25)),probe((0,.5))]
    values.extend(probe((0,0),(i,0)) for i in range(1,N))
    return np.stack(values).reshape(-1,3,N)
def trial(seed):
    rng=np.random.default_rng(6780000+seed);rows=[]
    for rep in range(12):
        visible=np.ones(N,bool);visible[rng.choice(N,49,replace=False)]=False
        cuts=np.where((~visible)&(~np.roll(visible,-1)))[0]
        if len(cuts)<2:continue
        def shift(i,j):return np.roll(L[i],j,axis=1)[:,visible].ravel()
        pairs=list(combinations(cuts,2))
        sets=[[shift(0,0)],[shift(1,j) for j in cuts],[shift(2,j) for j in cuts],[shift(3+k-j,j) for j,k in pairs]]
        H=np.vstack(sets);labels=np.repeat(np.arange(4),list(map(len,sets)))
        prior=np.concatenate([np.full(len(v),.25/len(v)) for v in sets])
        H2=H**2
        sigma=.006;noise=rng.normal(0,sigma,(16,H.shape[1]))
        fixed=(np.arange(H.shape[1])//visible.sum())==1
        for case,options in enumerate(sets+[[shift(3,j) for j in cuts]]):
            truth=options[rng.integers(len(options))]
            for method in ['one_time','multi','random']:
                p=prior.copy();used=np.zeros(H.shape[1],bool)
                order=rng.permutation(len(used))
                for t in range(16):
                    sc=p@H2-(p@H)**2
                    sc[used]=-1
                    if method=='one_time':sc[~fixed]=-1
                    a=order[t] if method=='random' else sc.argmax()
                    assert not used[a];used[a]=True
                    v=truth[a]+noise[t,a]
                    q=np.log(p+1e-300)-.5*((H[:,a]-v)/sigma)**2
                    p=np.exp(q-q.max());p/=p.sum()
                    if t in [3,7,15]:
                        probs=np.bincount(labels,weights=p)
                        rows.append([seed,rep,case,method,t+1,probs.argmax(),probs.max(),np.sqrt(np.mean((p@H-truth)**2))])
    return rows
if __name__=='__main__':
    L=build()
    with Pool(4) as pool:res=pool.map(trial,range(32))
    with open('alternatives.csv','w') as f:
        w=csv.writer(f);w.writerow('seed rep case method budget choice confidence rmse'.split())
        for a in res:w.writerows(a)
