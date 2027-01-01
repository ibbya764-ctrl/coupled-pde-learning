from learner import relation,lap,action
import numpy as np,csv
from multiprocessing import Pool
from scipy.stats import rankdata
def auc(x,y):
    n=y.sum()
    return (rankdata(x)[y].sum()-n*(n+1)/2)/(n*(len(y)-n))
def smooth(x):
    return x+.16*lap(x[...,None])[...,0]
def online(z):
    # All predictions for t+1 are stored before consulting z[t+1].
    F=np.zeros((5,256,2,2))
    rates=np.array([1,.5,.25,.125,.0625])[:,None,None,None]
    weight=np.ones((5,256))/5
    series=[];signals=[];fast=np.zeros((256,2,2))
    for t,x in enumerate(z[:-1]):
        p=action(F,x)
        mix=(weight[...,None]*p).sum(0)
        series.append(np.concatenate([p,mix[None],p.mean(0)[None],action(fast,x)[None],x[None]]))
        y=z[t+1]
        loss=smooth(((p-y)**2).sum(-1)/.14**2)
        signals.append(smooth((((mix-y)**2).sum(-1)/.14**2)[None])[0])
        # competition between rates, with diffusion and continual small replenishment
        q=weight*np.exp(-6*np.minimum(loss,4))
        q=q/q.sum(0)
        weight=.93*smooth(q)+.07/5
        # Diffuse only the change in each map
        inputs=np.broadcast_to(x,p.shape)
        delta=relation(inputs,y-p,n=18)
        F+=rates*delta
        fast=relation(x[None],y[None],n=36)[0]
    return np.array(series).transpose(1,0,2,3),np.array(signals)
names=['rate1','rate2','rate4','rate8','rate16','competitive','equal','previous','persistence']
def evaluate(seed):
    d=np.load(f'mixed{seed}.npz')
    z=d['z'];P,signal=online(z)
    change=d['change'][:,d['region']]
    start=16
    age=np.arange(len(change))[:,None]-np.maximum.accumulate(np.arange(len(change))[:,None]*change,axis=0)
    use=np.broadcast_to(np.arange(len(change))[:,None]>=start,age.shape)
    groups=[use,use&change,use&(age==1),use&(age>=2),use&(age>=8)]
    target=z[1:]
    rows=[]
    for key,p in zip(names,P):
        loss=((p-target)**2).sum(-1)
        norm=(target**2).sum(-1)
        rows.append([seed,key,*[np.sqrt(loss[g].sum()/norm[g].sum()) for g in groups],auc(loss[use],change[use]),auc(loss[:-1][use[:-1]],change[1:][use[:-1]])])
    np.savez(f'prediction{seed}.npz',P=P[[0,5,7]],signal=signal)
    return rows
if __name__=='__main__':
    with Pool(3) as pool:rows=pool.map(evaluate,range(1,17))
    with open('results.csv','w') as f:
        w=csv.writer(f);w.writerow('seed model all switch next later stable detected anticipated'.split())
        for row in rows:w.writerows(row)
