from recall import *
def test(seed):
    d=np.load(f'mixed{seed}.npz');z=d['z']
    M=relation(z[:-1],z[1:])
    data=np.load(f'new{seed}.npz')
    archive=data['growing']
    F=np.zeros_like(M[0])
    for k,(x,y) in enumerate(zip(z[:-1],z[1:])):
        F+=relation(x[None],(y-action(F,x))[None],n=18)[0]
        M[k]=F
    rng=np.random.default_rng(238000+seed)
    rows=[]
    for t,j in zip(*np.where((d['age']==0)&(d['visit']>1))):
        if t+2>=len(z):continue
        mask=d['region']==j
        same=d['ids'][:t,j]==d['ids'][t,j]
        assert not same[-12:].any()
        other=np.where((~same)&(np.arange(t)<t-12))[0]
        old=M[:t];x,y=z[t:t+2]
        E=((action(old,x)-y)**2).sum(-1)/.14**2
        for _ in range(4):E=smooth(E)
        w=np.exp(-E[:,mask]/.052)
        p=action(old[:,mask],y[mask])
        now=data['no_history'][t+1,mask];truth=z[t+2,mask]
        def read(drop):
            q=w.copy();q[drop]=0
            return (now+(q[...,None]*p).sum(0))/(1+q.sum(0)[:,None])
        full=read([])
        assert np.allclose(full,archive[t+1,mask])
        def loss(a):return ((a-truth)**2).sum()
        shuffle=np.mean([loss(read(rng.choice(other,size=same.sum(),replace=False))) for _ in range(10)])
        rows.append([seed,t,j,d['visit'][t,j],d['gap'][t,j],loss(full),loss(read(same)),shuffle,(truth**2).sum()])
    return rows
if __name__=='__main__':
    with Pool(3) as pool:rows=pool.map(test,range(1,17))
    with open('lesion2.csv','w') as f:
        w=csv.writer(f);w.writerow('seed t region visit gap full same_removed other_removed norm'.split())
        for row in rows:w.writerows(row)
