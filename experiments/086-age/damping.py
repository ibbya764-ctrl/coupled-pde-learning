from pack import *
def evolve(x,y,d,H,rho,jac=False):
    p=q=s=t=np.zeros_like(y)
    for _ in range(H):
        l=lap(y);v=y-x
        if jac:
            p,q=q,q+rho*(q-p)+d*lap(q)+l
            s,t=t,t+rho*(t-s)+d*lap(t)+v
        x,y=y,y+rho*v+d*l
    return (y,q,t) if jac else y
def fit2(f,learn):
    # start from previous learner; alternate updating local propagation and shared persistence
    d=reinforce(f)
    rho=1.
    for _ in range(5):
        x,y,t=starts(f,4)
        pred,a,b=evolve(x,y,d,4,rho,True)
        err=t-pred
        aa,ab,bb,ar,br=guided(np.stack([z.mean((0,1)) for z in [a*a,a*b,b*b,a*err,b*err]]),d,3)
        aa+=1e-6
        dr=(br-ab*ar/aa).sum()/((bb-ab*ab/aa).sum()+1e-7) if learn else 0
        new=np.clip(rho+.65*dr,.5,1.)
        d=np.clip(d+.65*(ar-ab*(new-rho))/aa,0,.46);rho=new
    return d,rho
def damp(seed):
    rng=np.random.default_rng(seed+620000);rows=[]
    banks={mode:Growing('growing') for mode in ['fixed','learn']}
    for i in range(6):
        for j,k in enumerate(rng.permutation(6)):
            ep=i*6+j
            rho=[1.,.93,.8][k%3]
            y,x=np.indices((16,16))
            D=np.where(x<8,.11,.29) if k>=3 else np.full((16,16),.21)
            u,v=waves(int(rng.integers(2**30)),.15,1,1,(1,4),2)[0][0]
            arr=[u,v]
            for _ in range(20):
                new=v+rho*(v-u)+D*lap(v)
                arr.append(new);u,v=v,new
            f=np.stack(arr[:10])[None]+rng.normal(0,.02,(1,10,16,16))
            for mode,bank in banks.items():
                d,r=fit2(f,mode=='learn')
                def propagate(x,y,d,H):return evolve(x,y,d,H,r)
                m=bank.step(f,d,propagate)
                for mem,c in enumerate([d,m]):
                    pred=propagate(f[:,-2],f[:,-1],c,12)
                    rows.append([seed,ep,k,rho,mode,mem,r,rel(pred,arr[-1][None])])
                bank=restore(pack(bank));banks[mode]=bank
    return rows
if __name__=='__main__':
 with Pool(8) as pool:rows=sum(pool.map(damp,range(24)),[])
 with open('damping.csv','w') as f:
    w=csv.writer(f);w.writerow('seed episode kind rho mode memory estimated error'.split());w.writerows(rows)
 for r in [1.,.93,.8]:
    for m in ['learn','fixed']:
        for k in [0,1]:
            z=np.array([a[6:] for a in rows if a[1]>=6 and a[3:6]==[r,m,k]])
            print(r,m,k,z.mean(0),np.mean(abs(z[:,0]-r)))
