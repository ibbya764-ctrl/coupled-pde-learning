from physical import *
class Field:
    def __init__(self,z,x,y,w,B,D=.09):
        # x,y are observations of the following wave, with no coordinate target
        x=x.reshape(len(z),32,12);y=y.reshape(len(z),32)
        h=x@B.T
        ij=tuple(np.rint(self.pos(z)).astype(int))
        self.F=np.zeros((41,41,2))
        G=np.zeros((41,41,2,2));b=self.F.copy()
        ht=h.transpose(0,2,1)
        np.add.at(G,ij,ht@h)
        np.add.at(b,ij,(ht@(y-x@w)[...,None])[...,0])
        rate=.85/(1+np.trace(G,axis1=-2,axis2=-1))
        for _ in range(120):
            F=self.F
            lap=sum(np.roll(F,s,j) for s in [-1,1] for j in [0,1])-4*F
            self.F=F+D*lap+rate[...,None]*(b-(G@F[...,None])[...,0])
    def pos(self,z):return np.clip(z.T/.032+20,0,40)
    def step(self,z):
        return np.stack([map_coordinates(v,self.pos(z),order=1) for v in self.F.transpose(2,0,1)],1)
def test(seed):
    rows=[];m=np.load('model%d.npz'%seed)
    for kind in ['covered','missing']:
        r=np.random.default_rng(1770000+seed)
        t=r.uniform(-np.pi,np.pi,768)
        if kind=='missing':t=np.sign(t)*np.pi/4+.75*t
        a=observe(r,m,t,.65,.003)
        j=t+np.pi/8;s=j+.65*np.sin(j)
        x,y,*_=sample(r,(1+.33*np.cos(s)).reshape(-1,16),(.23*np.sin(s)).reshape(-1,16),.003)
        methods={'reaction':Field(a,x,y,m['w'],m['B']),'isolated':Field(a,x,y,m['w'],m['B'],0),'shuffled':Field(np.random.default_rng(411+seed).permutation(a),x,y,m['w'],m['B'])}
        if seed==1:np.savez(kind+'.npz',F=methods['reaction'].F,source=a)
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
if __name__=='__main__':save(test,'reaction','seed coverage steps method error')
