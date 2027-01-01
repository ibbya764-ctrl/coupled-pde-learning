import numpy as np,csv
r=list(csv.DictReader(open('ablation.csv')))
assert len(r)==144
g=np.random.default_rng(981)
for h in ['1','4','8']:
    a=np.stack([[float(z['error'])*100 for z in r if z['steps']==h and z['method']==k] for k in ['matched','none','shuffled']])
    assert np.isfinite(a).all()
    print(h,'matched, no diffusion, shuffled',a.mean(1))
    for j in [1,2]:
        print('control minus matched 95%',np.percentile(g.choice(a[j]-a[0],(5000,16)).mean(1),[2.5,97.5]))
