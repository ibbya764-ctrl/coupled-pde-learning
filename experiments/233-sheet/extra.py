from predict import *
def run_field(z,F,current,k=16,spread=.12,correct=False,seed=0,reorder=False,align=False,gate=False):
    # Each memory location holds a physical field, its mass and a symmetry-breaking bias.
    rng=np.random.default_rng(233000+seed)
    bias=rng.uniform(.30,.65,(k,1))
    W=np.zeros((k,256,2,2));mass=np.zeros((k,256))
    P=np.zeros_like(z[:-1])
    for t in range(len(z)-2):
        x,y=z[t:t+2]
        residual=y-action(W,x)
        energy=(residual**2).sum(-1)/.14**2
        for _ in range(4):energy=smooth(energy)
        s=mass*np.exp(-energy/.052)
        P[t+1]=(current[t]+(s[...,None]*action(W,y)).sum(0))/(1+s.sum(0)[:,None])
        # Write after retrieval. Inactive locations compete at a finite cost.
        d=((F[t]-W)**2).sum((-1,-2))
        cost=smooth(d)*np.minimum(mass,1)+bias*np.maximum(0,1-mass)
        u=np.exp((cost.min(0)-cost)/.012)
        u/=u.sum(0)
        if align:
            # shared nearby addresses via diffusion of local competitive activity
            for _ in range(3):u=smooth(u)
            u=u**3
            u/=u.sum(0)
        if spread:
            order=rng.permutation(k) if reorder else np.arange(k)
            v=u[order]
            u[order]=v+spread*(np.roll(v,1,0)+np.roll(v,-1,0)-2*v)
        if correct:
            delta=residual[...,None]*x[None,:,None,:]/(.004+(x*x).sum(-1)[None,:,None,None])
            target=F[t]+np.minimum(1,mass)[...,None,None]*(W+delta-F[t])
        else:target=F[t]
        if gate:
            # Reduce storage of poorly predictive fields
            mismatch=((action(F[t],x)-y)**2).sum(-1)/.14**2
            u*=np.exp(-smooth(mismatch[None])[0]/.12)
        mass+=u
        W+=((u/np.maximum(mass,1.e-12))[...,None,None])*(target-W)
    assert np.isfinite(P).all() and (np.all(mass.sum(0)<=len(z)-2+1e-8) if gate else np.allclose(mass.sum(0),len(z)-2))
    return P,W,mass
configs={'shuffle':(.12,True,False,False),'aligned':(0,False,True,False),'both':(.12,False,True,False),'aligned_shuffle':(.12,True,True,False),'gated':(0,False,True,True)}
def run(seed):
    d=np.load(f'mixed{seed}.npz');c=np.load(f'cache{seed}.npz')
    F=c['F'];z=d['z'];now=c['now']
    out={}
    for name,(spread,shuffle,align,gate) in configs.items():
        out[name],W,m=run_field(z,F,now,16,spread,False,seed,shuffle,align,gate)
        if seed==1:np.savez(name+'.npz',W=W,m=m)
    np.savez(f'extra{seed}.npz',**out)
    reg=d['region']
    age,visit,gap,ids=[d[k][:,reg] for k in ['age','visit','gap','ids']]
    assert np.all(gap[visit>1]>=3)
    masks={'all':ids>=0,'initial':(visit==1)&(ids<6),'novel':ids>=6,'repeat':visit>1,'second':visit==2,'long':gap>=6}
    rows=[]
    for name,P in out.items():
        a=((P-z[1:])**2).sum(-1);b=(z[1:]**2).sum(-1)
        for label,mask in masks.items():
            mask=mask.copy();mask[:1]=False
            for k in [-1,0,1,2,3,4,5]:
                g=mask if k<0 else mask&(age==k)
                if g.any():rows.append([seed,name,label,k,np.sqrt(a[g].sum()/b[g].sum()),g.sum()])
    return rows
if __name__=='__main__':
    with Pool(3) as pool:rows=pool.map(run,range(1,17))
    with open('extra.csv','w') as f:
        w=csv.writer(f);w.writerow('seed method category age error n'.split())
        for row in rows:w.writerows(row)
