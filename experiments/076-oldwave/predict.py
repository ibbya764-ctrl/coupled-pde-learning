from shared import *
def loop(U,S,weights):
    prev,cur=U[:,0],U[:,1]
    for step in range(12):
        lap=apply(cur[:,None],S[...,2:])[0,:,0]
        prev,cur=cur,weights[0]*cur+weights[1]*prev+weights[2]*lap
    return cur
def reg(A,B,S,cross):
    def design(U):
        lap=apply(U[:,1:-1],S[...,2:])[0]
        return np.stack([U[:,1:-1],U[:,:-2],lap,U[:,2:]],-1).reshape(-1,4)
    x=design(A)
    y=design(B) if cross else x
    K=(x.T@y+y.T@x)/2
    return np.linalg.solve(K[:3,:3],K[:3,3])
def test(seed):
    T,p,I,q,S,G=learn(seed)
    out=[];dt=.15
    fixed=reg(waves(seed*400+301,.15,2)[0],None,S,False)
    for name,speed,band in [('familiar',1,(1,3.4)),('changed',1.5,(1,3.4)),('fine',1,(3.5,5.5))]:
        for noise,correlation in [(0.,0.),(.02,0.),(.02,.9)]:
            rng=np.random.default_rng(8800+seed)
            def sensors(f):
                e=rng.normal(size=f.shape)
                return f+noise*e,f+noise*(correlation*e+np.sqrt(1-correlation**2)*rng.normal(size=e.shape))
            U=waves(9080+seed,dt,3,speed,band,70)[0]
            A,B=sensors(U)
            var=np.mean((A-B)**2)/2
            # learn temporal acceleration vs spatial field relation via cross-sensor regression
            def data(x):
                w=T[...,:1]*dt**p[0]
                v=apply(x,w)[0]
                acc=apply(v,w)[0][:,32:]
                lap=apply(x[:,32:],S[...,2:])[0]
                return acc,lap
            a,l=data(A);b,m=data(B)
            ratio=((a*m+b*l).mean()/2)/(l*m).mean()
            # additional shared velocity filter with noise variance learned from sensor pair
            tuned=solve(pool_stats(G[0],p[0],range(4)),var*np.sum(TRAIN**(2*p[0])))[...,:1]*dt**p[0]
            F=waves(9450+seed,dt,3,speed,band,45)
            C,E=sensors(F[0])
            rate=rel(apply(C,T[...,:1]*dt**p[0])[0][:,16:],F[1,:,16:])
            filtered=rel(apply(C,tuned)[0][:,16:],F[1,:,16:])
            for model,weights in [('fixed',fixed),('single',reg(A,None,S,False)),('paired',reg(A,B,S,True))]:
                u=loop(C,S,weights)
                err=rel(u,F[0,:,13])
                out.append([seed,name,speed,noise,correlation,model,np.sqrt(var),ratio,rate,filtered,*weights,err,rel(C[:,1],F[0,:,13])])
                if seed==0 and name=='changed' and noise==.02 and correlation==0:
                    np.savez(model+'.npz',u=u[0],true=F[0,0,13],start=C[0,1])
    return out
if __name__=='__main__':
 with Pool(6) as pool:rows=sum(pool.map(test,range(12)),[])
 with open('forecast.csv','w') as f:
    w=csv.writer(f);w.writerow('seed condition speed noise correlation model estimated_noise ratio rate filtered w0 w1 wlap forecast persistence'.split());w.writerows(rows)
 for key in sorted(set(tuple(r[1:5]) for r in rows)):
    a=np.array([r[6:] for r in rows if tuple(r[1:5])==key]).reshape(12,3,-1)
    print(key,'noise ratio rate filtered',a[:,0,:4].mean(0).round(4),'forecast',a[:,:,-2].mean(0).round(5),'max',a[:,:,-2].max(0).round(4))
