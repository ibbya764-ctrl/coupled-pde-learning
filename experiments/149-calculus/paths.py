from flow import *
def paths(prior):
    return np.stack([np.abs(delta(prior,j))<.21 for j in [-1,-2]])
def spread(n,c,mask):
    z=np.stack([n,c])
    for _ in range(3):
        change=0
        for j,m in zip([-1,-2],mask):
            f=m*delta(z,j)
            change+=f-np.roll(f,1,j)
        z+=.15*change
    return ratio(*z)
def test(seed):
    rng=np.random.default_rng(1560000+seed);tr,P=geometry(rng);Q=projector(((tr//8)//2)*4+(tr%8)//2)
    bank=[fit(simulate(rng,P,Q,12,k)[0])[k] for k in (0,1)]
    y,x=np.indices((16,16));rows=[]
    stripe=(x%4<2)*1.;wave=.5+.45*np.sin(2*np.pi*x/16)
    for name,k in [('stripe',stripe),('patch',rng.uniform(size=64)[tr].reshape(16,16)),('wave',wave),('mixed',np.where(y<8,stripe,wave))]:
        g,_=simulate(rng,P,Q,8,k)
        loss,c=mixed(g[:,:4],bank);n=(loss[0]-loss[1]+c)/2
        mask=paths(ratio(n.sum(0),c.sum(0)))
        for cond,target in [('same',k),('reversed',1-k),('moved',np.roll(k,(3,5),(0,1)))]:
            g,u=simulate(rng,P,Q,8,target)
            loss,c=mixed(g[:,:4],bank);n=(loss[0]-loss[1]+c)/2
            raw=ratio(n,c)
            safe=mask[:,None] & np.stack([abs(delta(raw,j))<.55 for j in [-1,-2]])
            guesses=dict(raw=raw,fixed=fixed(n,c),paths=spread(n,c,mask),guard=spread(n,c,safe),current=spread(n,c,np.stack([abs(delta(raw,j))<.55 for j in [-1,-2]])))
            if seed==0:
                assert np.allclose(guesses['fixed'],spread(n,c,np.ones_like(mask)))
                if name=='mixed':np.savez('map_'+cond+'.npz',truth=target,**{key:v[0] for key,v in guesses.items()})
            for method,z in guesses.items():
                rows.append([seed,name,cond,method,err(mixed(g[:,:4],bank,z),u[:,15]),np.mean(abs(z-target))])
    return rows
if __name__=='__main__':
    with Pool(5) as p:res=p.map(test,range(32))
    with open('paths.csv','w') as f:
        w=csv.writer(f);w.writerow('seed case change method error mae'.split())
        for rows in res:w.writerows(rows)
