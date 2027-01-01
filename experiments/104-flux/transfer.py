from flow import *
def test(seed):
    rng=np.random.default_rng(1320000+seed);tr,P=geometry(rng);Q=projector(((tr//8)//2)*4+(tr%8)//2)
    bank=[fit(simulate(rng,P,Q,12,k)[0])[k] for k in (0,1)]
    y,x=np.indices((16,16));rows=[]
    stripe=(x%4<2)*1.
    cells=tr.reshape(16,16)
    for name,k in [('stripe',stripe),('patch',rng.uniform(size=64)[cells])]:
        g,_=simulate(rng,P,Q,8,k)
        loss,c=mixed(g[:,:4],bank);n=(loss[0]-loss[1]+c)/2
        prior=ratio(n.sum(0),c.sum(0))
        for cond,target in [('reversed',1-k),('new_values',.25+.45*k if name=='stripe' else rng.uniform(size=64)[cells]),('moved',np.roll(k,(3,5),(0,1)))]:
            g,u=simulate(rng,P,Q,12,target)
            loss,c=mixed(g[:,:4],bank);n=(loss[0]-loss[1]+c)/2
            for method,z in dict(raw=ratio(n,c),fixed=fixed(n,c),adaptive=flow(n,c),edges=flow(n,c,prior),reuse=prior,known=target).items():
                rows.append([seed,name,cond,method,err(mixed(g[:,:4],bank,z),u[:,15]),np.mean(abs(z-target))])
    return rows
if __name__=='__main__':
    with Pool(5) as p:res=p.map(test,range(32))
    with open('transfer.csv','w') as f:
        w=csv.writer(f);w.writerow('seed case change method error mae'.split())
        for rows in res:w.writerows(rows)
