from reaction import *
class Feedback(Field):
    def __init__(self,z,x,y,w,B,D=.012):
        x=x.reshape(len(z),32,12);y=y.reshape(len(z),32)
        H=x@B.T
        self.F=np.zeros((41,41,2))
        pos=self.pos(z)
        i,j=pos.astype(int);u,v=pos-[i,j]
        idx=np.stack([41*(i+a)+(j+b) for a in [0,1] for b in [0,1]])
        weight=np.stack([f*g for f in (1-u,u) for g in (1-v,v)])
        g=H.transpose(0,2,1)@H
        b=(H.transpose(0,2,1)@(y-x@w)[...,None])[...,0]
        rate=.85/(.1+np.bincount(idx.ravel(),(weight*np.trace(g,axis1=-2,axis2=-1)).ravel(),minlength=1681))
        for _ in range(160):
            f=self.F.reshape(-1,2)
            pred=(weight[...,None]*f[idx]).sum(0)
            e=b-(g@pred[...,None])[...,0]
            delta=np.stack([np.bincount(idx.ravel(),(weight*s).ravel(),minlength=1681) for s in e.T],-1)
            lap=sum(np.roll(self.F,s,j) for s in [-1,1] for j in [0,1])-4*self.F
            f+=D*lap.reshape(-1,2)+rate[:,None]*delta
def test(seed):
    rows=[];m=np.load('model%d.npz'%seed)
    for kind in ['covered','missing']:
        r=np.random.default_rng(1770000+seed)
        t=r.uniform(-np.pi,np.pi,768)
        if kind=='missing':t=np.sign(t)*np.pi/4+.75*t
        a=observe(r,m,t,.65,.003)
        j=t+np.pi/8;s=j+.65*np.sin(j)
        x,y,*_=sample(r,(1+.33*np.cos(s)).reshape(-1,16),(.23*np.sin(s)).reshape(-1,16),.003)
        methods={'feedback':Feedback(a,x,y,m['w'],m['B']),'weak':Feedback(a,x,y,m['w'],m['B'],.001)}
        if seed==1:np.savez(kind+'2.npz',F=methods['feedback'].F,source=a)
        t=r.uniform(-np.pi/4,np.pi/4,192)
        z=observe(r,m,t,.65,.003)
        for h in [1,4,8]:
            s=t+h*np.pi/8;s+=.65*np.sin(s)
            c=1+.33*np.cos(s);d=.23*np.sin(s)
            _,_,A,H,U,V=sample(r,c.reshape(-1,16),d.reshape(-1,16),0.)
            for mode,f in methods.items():
                q=z.copy()
                for _ in range(h):q=f.step(q)
                W=m['w']+q.reshape(-1,16,1,2)@m['B']
                u,v=rollout(A[1],H[1],W)
                err=np.sqrt(((u-U)**2+(v-V)**2).sum()/(U**2+V**2).sum())
                rows.append([seed,kind,h,mode,err])
    return rows
if __name__=='__main__':save(test,'feedback','seed coverage steps method error')
