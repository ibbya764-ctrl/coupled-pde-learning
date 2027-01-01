from damping import *
def run(seed):
    rows=[]
    for case in ['uniform','spatial','switch']:
        rng=np.random.default_rng(644000+seed)
        banks={m:Growing('growing') for m in ['fixed','learn']}
        for ep in range(24):
            D=np.where(np.indices((16,16))[1]<8,.12,.28) if ep%2 else np.full((16,16),.22)
            rate=[.04,.12,.20][(ep//2)%3]
            rho=np.exp(-rate)
            u,y=waves(int(rng.integers(2**30)),.15,1,1,(1,4),2)[0][0]
            v=y-u;arr=[u]
            for t in range(21):
                damp=rate
                if case=='spatial':damp=rate*np.where(np.indices(D.shape)[0]<8,.3,1.7)
                if case=='switch' and t>=9:damp=.24-rate
                for _ in range(4):
                    acc=np.zeros_like(u)
                    for axis in [0,1]:
                        g=(D+np.roll(D,1,axis))*.5
                        f=g*(np.roll(u,1,axis)-u)
                        acc+=f-np.roll(f,-1,axis)
                    v=np.exp(-damp*.25)*v+acc*.25
                    u=u+v*.25
                arr.append(u)
            f=np.stack(arr[:10])[None]+rng.normal(0,.02,(1,10,16,16))
            for mode,m in banks.items():
                d,r=fit2(f,mode=='learn')
                def propagate(x,y,d,H):return evolve(x,y,d,H,r)
                retained=m.step(f,d,propagate)
                for mem,w in enumerate([d,retained]):
                    pred=propagate(f[:,-2],f[:,-1],w,12)[0]
                    rows.append([seed,ep,case,mode,mem,rho,r,rel(pred,u),np.mean((pred-u)**2)**.5])
    return rows
if __name__=='__main__':
 with Pool(8) as pool:rows=sum(pool.map(run,range(24)),[])
 with open('transfer.csv','w') as f:
    w=csv.writer(f);w.writerow('seed episode case mode memory equivalent_rho estimated error rmse'.split());w.writerows(rows)
 for c in ['uniform','spatial','switch']:
    for m in ['fixed','learn']:
        for k in [0,1]:
            z=np.array([r[-2:] for r in rows if r[1]>=6 and r[2:5]==[c,m,k]])
            print(c,m,k,z.mean(0))
