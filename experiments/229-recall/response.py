from predict import *
def respond(z,base):
    # base[k,t] was made using observations through t inclusive
    raw,bank,fresh=base
    out=[];surprises=[]
    A=np.zeros((3,256,2,2));rate=np.array([1.,.25,1.])[:,None,None,None]
    w=np.zeros(256)
    for t,x in enumerate(z[:-1]):
        p=action(A,x)
        out.append(np.stack([p[0],p[1],p[2],(1-w[:,None])*bank[t]+w[:,None]*fresh[t],(1-w[:,None])*raw[t]+w[:,None]*fresh[t],.5*raw[t]+.5*fresh[t]]))
        y=z[t+1]
        err=smooth((((y-p[2])**2).sum(-1)/.14**2)[None])[0]
        w=err**2/(err**2+.2**2)
        surprises.append(err)
        step=relation(np.broadcast_to(x,p.shape),y-p,n=18)
        A+=rate*step
        fast=relation(x[None],y[None],n=36)[0]
        # Local continuous replacement by fresh relation, no threshold or reset signal
        A[2]+=w[:,None,None]*(fast-A[2])
    return np.array(out).transpose(1,0,2,3),np.array(surprises)
def test(seed):
    d=np.load(f'mixed{seed}.npz');z=d['z']
    base=np.load(f'prediction{seed}.npz')['P']
    P,signal=respond(z,base)
    assert np.allclose(P[0],base[0])
    methods=['rate1','rate4','replace','bank_blend','fast_blend','half_blend']
    change=d['change'][:,d['region']]
    start=16
    age=np.arange(len(change))[:,None]-np.maximum.accumulate(np.arange(len(change))[:,None]*change,axis=0)
    use=np.broadcast_to(np.arange(len(change))[:,None]>=start,age.shape)
    groups=[use,use&change,use&(age==1),use&(age>=2),use&(age>=8)]
    target=z[1:]
    rows=[]
    for key,p in zip(methods,P):
        loss=((p-target)**2).sum(-1)
        norm=(target**2).sum(-1)
        rows.append([seed,key,*[np.sqrt(loss[g].sum()/norm[g].sum()) for g in groups],auc(loss[use],change[use]),auc(loss[:-1][use[:-1]],change[1:][use[:-1]])])
    np.savez(f'response{seed}.npz',P=P[[2,3,4]],signal=signal)
    return rows
if __name__=='__main__':
    with Pool(3) as pool:rows=pool.map(test,range(1,17))
    with open('response.csv','w') as f:
        w=csv.writer(f);w.writerow('seed model all switch next later stable detected anticipated'.split())
        for row in rows:w.writerows(row)
