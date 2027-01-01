from test import *
def guided(a,d,n,limit=.055):
    # Freeze edge conductance over one fast replay; conservative face flux.
    g=[.18*np.exp(-((d-np.roll(d,1,j))/limit)**2) for j in (-2,-1)]
    for _ in range(n):
        z=np.zeros_like(a)
        for j,G in zip((-2,-1),g):
            flux=(np.roll(a,1,j)-a)*G
            z+=flux-np.roll(flux,-1,j)
        a=a+z
    return a
def reinforce(f,steps=4,H=4):
    d=fit(f,H,0,False)
    x,y,t=starts(f,H)
    for j in range(3):
        pred,q=advance(x,y,d,H,True)
        evidence=(q*q).mean((0,1))
        reward=(q*(t-pred)).mean((0,1))
        top,bot=guided(np.stack([evidence*d+reward,evidence]),d,steps)
        d=np.clip(.25*d+.75*top/(bot+1e-9),0,.48)
    return d
def scene2(rng,kind,n):
    y,x=np.indices((16,16))
    D=[np.full_like(x,.105,float),np.full_like(x,.26,float),np.where((x+2*y)%16<7,.15,.32),.23+.115*np.cos(x*np.pi/8)*np.sin(y*np.pi/8)][kind]
    init=waves(int(rng.integers(2**30)),.15,1,1,(1,4),2)[0][0]
    u,v=init;arr=[u,v]
    for _ in range(n-2):
        u,v=v,2*v-u+D*lap(v)
        arr.append(v)
    return np.stack(arr)[None],D
def trial(seed):
    rows=[]
    for split in ['prior','fresh','noisy','moving']:
        n=10
        rng=np.random.default_rng(dict(prior=4321,fresh=9865,noisy=9865,moving=76523)[split]+seed)
        bank=[];previous=None
        seq=[0,2,1,3,1,2,0,3,2,1,0,3,1,3,0,2]
        if split!='prior':
            seq=sum([list(rng.permutation(4)) for _ in range(4)],[])
        for ep,k in enumerate(seq):
            F,D=(scene if split=='prior' else scene2)(rng,k,n+12)
            if split=='moving':
                shift=rng.integers(0,16);F=np.roll(F,shift,axis=-1);D=np.roll(D,shift,axis=-1)
            f=F[:,:n]+rng.normal(0,.07 if split=='noisy' else .035,F[:,:n].shape)
            d=reinforce(f)
            models={'local':fit(f,4,0,False),'smooth':fit(f),'edges':d,'global':fit(f,4,-1,False),'one':reinforce(f,H=1),'oracle':D}
            # competition by spatially averaged replay loss then local surprise
            if bank:
                stack=np.stack([w for w,count in bank]+[d])
                x,y,t=starts(f,4)
                losses=((advance(x[None],y[None],stack[:,None,None],4)-t)**2).mean((1,2))
                risk=losses.mean((1,2))
                ix=risk[:-1].argmin()
                w,count=bank[ix]
                reuse=risk[ix]<1.7*risk[-1]
                if reuse:
                    a,b=guided(losses[[ix,-1]],d,3)
                    trust=np.clip((a-b)/(a+b+1e-7),0,1)
                    blended=(count*w+d)/(count+1)
                    models['recall']=w
                    models['average']=blended
                    models['integrated']=blended+trust*(d-blended)
                    bank[ix]=blended,count+1
            else:reuse=False
            if not reuse:
                if len(bank)<6:bank.append((d,1))
                models.update(recall=d,average=d,integrated=d)
            for label,m in models.items():
                pred=roll(f,m);rows.append([seed,split,ep,k,label,len(bank),int(reuse),rel(pred,F[:,-1]),rel(m,D)])
                if split=='fresh' and seed==0 and k==2 and ep>=12:np.savez('fresh_'+label+'.npz',D=D,d=m,actual=F[0,-1],pred=pred[0])
    return rows
if __name__=='__main__':
 with Pool(8) as pool:rows=sum(pool.map(trial,range(12)),[])
 with open('edges.csv','w') as f:
    wr=csv.writer(f);wr.writerow('seed split episode kind model bank_size reused error map_error'.split());wr.writerows(rows)
