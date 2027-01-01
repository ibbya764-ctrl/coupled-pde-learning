from radial import *
def candidates(C,A,B,S):
    w=reg(A,B,S,True)
    return [stable(C,S,w,A,B,'bound'),stable(C,S,w,A,B,'band'),radial(C,A,B,'shell')]
def trial3(seed):
    S=learn(seed)[4];out=[]
    for name,speed,band in [('familiar',1,(1,3.4)),('changed',1.5,(1,3.4)),('fine',1,(3.5,5.5))]:
        for noise,correlation in [(0.,0.),(.02,0.),(.02,.9)]:
            rng=np.random.default_rng(8800+seed)
            def sensors(f):
                e=rng.normal(size=f.shape)
                return f+noise*e,f+noise*(correlation*e+np.sqrt(1-correlation**2)*rng.normal(size=e.shape))
            A,B=sensors(waves(9080+seed,.15,3,speed,band,70)[0])
            loss=[]
            for j in range(3):
                mask=np.arange(3)!=j
                # evaluate other movies at several points in time
                Y=np.stack([A[j,t:t+14] for t in range(0,57,14)])
                loss.append([rel(u,Y[:,13]) for u in candidates(Y,A[mask],B[mask],S)])
            choice=np.argmin(np.mean(loss,0))
            for label,offset in [('prior',9450),('fresh',75000)]:
                F=waves(offset+seed,.15,3,speed,band,45)
                C,E=sensors(F[0])
                preds=candidates(C,A,B,S)
                errs=[rel(u,F[0,:,13]) for u in preds]
                out.append([seed,name,noise,correlation,label,choice,*errs,errs[choice]])
                if label=='fresh' and seed==0 and noise==.02 and correlation==0:
                    np.savez('show_'+name+'.npz',start=C[0,1],true=F[0,0,13],pred=preds[choice][0],choice=choice)
    return out
if __name__=='__main__':
 with Pool(6) as pool:rows=sum(pool.map(trial3,range(12)),[])
 with open('route.csv','w') as f:
    w=csv.writer(f);w.writerow('seed condition noise correlation split choice bound band shell chosen'.split());w.writerows(rows)
 for key in sorted(set(tuple(r[1:5]) for r in rows)):
    v=np.array([r[5:] for r in rows if tuple(r[1:5])==key])
    print(key,np.bincount(v[:,0].astype(int),minlength=3),v[:,1:].mean(0).round(5))
