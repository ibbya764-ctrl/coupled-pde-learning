from flow import *
def rollout(u,v,W):
    h=u+.5*dt*predict_rate(u,v,W);k=v+.5*dt*predict_rate(v,u,W)
    p,q=u,v
    u,v=u+dt*predict_rate(h,k,W),v+dt*predict_rate(k,h,W)
    for i in range(12):
        p,q,u,v=u,v,p+2*dt*predict_rate(u,v,W),q+2*dt*predict_rate(v,u,W)
    return u,v
def physical(seed):
    r=np.random.default_rng(1770000+seed);m=np.load('model%d.npz'%seed)
    rows=[];step=np.pi/8;warp=.65
    for kind in ['covered','missing']:
        r=np.random.default_rng(1770000+seed)
        t=r.uniform(-np.pi,np.pi,768)
        if kind=='missing':t=np.sign(t)*np.pi/4+.75*t
        a=observe(r,m,t[:len(t)//16*16],warp,.003)
        b=observe(r,m,t[:len(t)//16*16]+step,warp,.003)
        fw=Transport(a,b)
        t=r.uniform(-np.pi/4,np.pi/4,192)
        z=observe(r,m,t,warp,.003)
        for h in [1,4,8]:
            s=t+h*step;s+=warp*np.sin(s)
            c=1+.33*np.cos(s);d=.23*np.sin(s)
            X,Y,A,H,U,V=sample(r,c.reshape(-1,16),d.reshape(-1,16),0.)
            for mode in ['unchanged','affine','displace','local','oracle']:
                q=z.copy()
                if mode=='oracle':q=infer(X,Y,m['w'],m['B'],8).mean(2).reshape(-1,2)
                elif mode!='unchanged':
                    for _ in range(h):q=fw.apply(q,mode)
                W=m['w']+q.reshape(-1,16,1,2)@m['B']
                u,v=rollout(A[1],H[1],W)
                err=np.sqrt(((u-U)**2+(v-V)**2).sum()/(U**2+V**2).sum())
                rows.append([seed,kind,h,mode,err])
    return rows
if __name__=='__main__':save(physical,'waves','seed coverage steps method error')
