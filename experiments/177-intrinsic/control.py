from feedback import *
def test(seed):
    rows=[];m=np.load('model%d.npz'%seed)
    for kind in ['covered']:
        r=np.random.default_rng(1870000+seed)
        t=r.uniform(-np.pi,np.pi,768)
        if kind=='missing':t=np.sign(t)*np.pi/4+.75*t
        a=observe(r,m,t,.65,.003)
        j=t+np.pi/8;s=j+.65*np.sin(j)
        x,y,*_=sample(r,(1+.33*np.cos(s)).reshape(-1,16),(.23*np.sin(s)).reshape(-1,16),.003)
        methods={'matched':Feedback(a,x,y,m['w'],m['B']),'none':Feedback(a,x,y,m['w'],m['B'],0.),'shuffled':Feedback(np.random.default_rng(411+seed).permutation(a),x,y,m['w'],m['B'])}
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
if __name__=='__main__':save(test,'ablation','seed coverage steps method error')
