import numpy as np,csv,collections
g=list(csv.DictReader(open('geometry.csv')))
e=list(csv.DictReader(open('errors.csv')))
assert len(g)==80 and len(e)==960
r=np.random.default_rng(307)
for kind in ['curve','arc','loop','disk','gap']:
    rows=[a for a in g if a['kind']==kind]
    print(kind,collections.Counter(a['label'] for a in rows),np.round(np.median([[float(a['thickness']),float(a['ratio'])] for a in rows],0),4))
    if kind=='gap':continue
    for cond in ['clean','noise','shift']:
        s=[a for a in e if a['kind']==kind and a['condition']==cond]
        vals={k:np.array([float(a['error'])*100 for a in s if a['method']==k]) for k in ['field','average','project','gated','pooled']}
        assert np.isfinite(list(vals.values())).all()
        d=vals['average']-vals['gated']
        print(cond,np.round([v.mean() for v in vals.values()],3),'gain CI',np.round(np.percentile(r.choice(d,(4000,16)).mean(1),[2.5,97.5]),3))
