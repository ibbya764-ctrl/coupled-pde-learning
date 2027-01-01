from predict import *
def remember(z,F,current):
    out={k:np.zeros_like(z[:-1]) for k in ['fifo16','stride12','reservoir']}
    # Historical snapshots, unmodified. Never more than 16 per strategy.
    rng=np.random.default_rng(984)
    idx=[]
    for t in range(len(z)-2):
        x,y=z[t:t+2]
        for name,i in [('fifo16',list(range(max(t-16,0),t))),('stride12',list(range(5,t,12))),('reservoir',idx)]:
            assert len(i)<=16
            if not i:out[name][t+1]=current[t];continue
            B=F[i]
            E=((action(B,x)-y)**2).sum(-1)/.14**2
            for _ in range(4):E=smooth(E)
            s=np.exp(-E/.052)
            out[name][t+1]=(current[t]+(s[...,None]*action(B,y)).sum(0))/(1+s.sum(0)[:,None])
        if t<16:idx.append(t)
        else:
            j=rng.integers(t+1)
            if j<16:idx[j]=t
    return out
def run(seed):
    d=np.load(f'mixed{seed}.npz');c=np.load(f'cache{seed}.npz');z=d['z']
    out=remember(z,c['F'],c['now'])
    np.savez(f'control{seed}.npz',**out)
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
    with open('control.csv','w') as f:
        w=csv.writer(f);w.writerow('seed method category age error n'.split())
        for row in rows:w.writerows(row)
