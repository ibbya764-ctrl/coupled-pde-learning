from strength import *
def ratio(n,c):return np.clip(n/(c+1e-12),0,1)
def fixed(n,c):
    for _ in range(3):
        n=n+.15*sum(spatial(n));c=c+.15*sum(spatial(c))
    return ratio(n,c)
def delta(x,j):return np.roll(x,-1,j)-x
def flow(n,c,prior=None,scale=.22,L=.00045):
    k=ratio(n,c)
    D=[np.ones_like(k) for j in [-1,-2]]
    for t in range(14):
        force=n-c*k;den=c.copy()
        for i,j in enumerate([-1,-2]):
            h=delta(k,j)
            target=1/(1+(h/scale)**4)
            if prior is not None:target*=.03+.97/(1+(delta(prior,j)/scale)**4)
            D[i]=.4*D[i]+.6*target if t else target
            f=D[i]*h
            force+=L*(f-np.roll(f,1,j))
            den+=L*(D[i]+np.roll(D[i],1,j))
        k=np.clip(k+.8*force/(den+1e-12),0,1)
    return k
def run(seed):
    rng=np.random.default_rng(1120000+seed);tr,P=geometry(rng);Q=projector(((tr//8)//2)*4+(tr%8)//2)
    bank=[fit(simulate(rng,P,Q,12,k)[0])[k] for k in (0,1)]
    y,x=np.indices((16,16));rows=[]
    wave=.5+.45*np.sin(2*np.pi*x/16)
    stripe=(x%4<2)*1.
    patterns=dict(wave=wave,stripe=stripe,half=1.*(x<8),mixed=np.where(y<8,stripe,wave),diagonal=1.*((x+y)%6<3),patch=rng.uniform(size=64)[tr].reshape(16,16),weak=x*0+.3)
    for name,k in patterns.items():
        g,u=simulate(rng,P,Q,20,k)
        loss,c=mixed(g[:,:4],bank);n=(loss[0]-loss[1]+c)/2
        prior=ratio(n[:8].sum(0),c[:8].sum(0))
        n,c,g,u=n[8:],c[8:],g[8:,:4],u[8:,15]
        guesses=dict(raw=ratio(n,c),fixed=fixed(n,c),uniform=flow(n,c,scale=1e5),adaptive=flow(n,c),memory=flow(n,c,prior),shift=flow(n,c,np.roll(prior,(3,5),(0,1))),reuse=np.broadcast_to(prior,c.shape),known=np.broadcast_to(k,c.shape))
        for key,z in guesses.items():
            assert np.isfinite(z).all() and z.min()>=0 and z.max()<=1
            rows.append([seed,name,key,err(mixed(g,bank,z),u),np.mean(abs(z-k))])
        if seed==0:np.savez(name+'.npz',**{key:z[0] for key,z in guesses.items()})
    return rows
if __name__=='__main__':
    with Pool(5) as p:res=p.map(run,range(32))
    with open('flow.csv','w') as f:
        w=csv.writer(f);w.writerow('seed case method error mae'.split())
        for rows in res:w.writerows(rows)
