from edges import *
class Archive:
    def __init__(self,bits=None,slots=6):
        self.bits=bits;self.slots=slots;self.maps=[]
    def store(self,d):
        if not self.bits:return d.copy()
        return np.rint(d*((2**self.bits-1)/.48)).astype(np.uint8)
    def restore(self,d):
        return d if not self.bits else d*(.48/(2**self.bits-1))
    def use(self,f,d):
        if self.maps:
            stack=np.stack([self.restore(w) for w,n in self.maps]+[d])
            x,y,t=starts(f,4)
            losses=((advance(x[None],y[None],stack[:,None,None],4)-t)**2).mean((1,2))
            risk=losses.mean((1,2));ix=risk[:-1].argmin()
            if risk[ix]<1.7*risk[-1]:
                a,b=guided(losses[[ix,-1]],d,3)
                trust=np.clip((a-b)/(a+b+1e-7),0,1)
                n=self.maps[ix][1]
                blended=(n*stack[ix]+d)/(n+1)
                self.maps[ix]=(self.store(blended),n+1)
                return blended+trust*(d-blended),1
        if len(self.maps)<self.slots:self.maps.append((self.store(d),1))
        return d,0
def alternate(rng,k,n,kind):
    # Separate solver. Flux form with interface conductivity and four substeps.
    y,x=np.indices((16,16))
    D=[np.full_like(x,.14,float),np.full_like(x,.29,float),np.where((x+y)%16<8,.14,.31),.23+.09*np.cos((x-y)*np.pi/8)][k]
    speed=[1,1.5,1,1.5][k];band=(1,3.4) if k<2 else (3.5,5.5)
    F=waves(int(rng.integers(2**30)),.15,1,speed,band,n)[0]
    if kind=='analytic':return F
    if kind=='matched':return scene2(rng,k,n)[0]
    u=F[0,0];v=F[0,1]-u;arr=[u]
    for _ in range(n-1):
        for j in range(4):
            acc=np.zeros_like(u)
            for axis in (0,1):
                edge=.5*(D+np.roll(D,1,axis))
                flux=edge*(np.roll(u,1,axis)-u)
                acc+=flux-np.roll(flux,-1,axis)
            v=v+.25*acc;u=u+.25*v
        arr.append(u)
    return np.stack(arr)[None]
def check(seed):
    rows=[]
    for kind in ['analytic','matched','flux']:
        rng=np.random.default_rng(155000+seed)
        seq=sum([list(rng.permutation(4)) for _ in range(4)],[])
        archives={'full':Archive(),'8bit':Archive(8),'4bit':Archive(4),'single':Archive(slots=1)}
        for ep,k in enumerate(seq):
            F=alternate(rng,k,22,kind)
            f=F[:,:10]+rng.normal(0,.035,F[:,:10].shape)
            d=reinforce(f)
            models={'edges':(d,0),'equal_steps':(reinforce(f,0),0),'local':(fit(f,4,0,False),0),'smooth':(fit(f),0),'global':(fit(f,4,-1,False),0)}
            for m,bank in archives.items():models[m]=bank.use(f,d)
            for m,(c,r) in models.items():
                pred=roll(f,c);err=rel(pred,F[:,-1])
                rows.append([seed,kind,ep,k,m,err,r,len(archives[m].maps) if m in archives else 0])
                if seed==0 and ep>=12 and k==2:
                    np.savez('sample_'+kind+'_'+m+'.npz',visible=f,d=c,actual=F[0,-1],pred=pred[0])
    return rows
if __name__=='__main__':
 with Pool(7) as pool:rows=sum(pool.map(check,range(24)),[])
 with open('confirm.csv','w') as f:
    wr=csv.writer(f);wr.writerow('seed world episode kind model error reused size'.split());wr.writerows(rows)
