import numpy as np
from summarize import groups
from direct import setup
for table,start in [('results',901),('direct',921)]:
    panels=list(groups(table))
    assert len(panels)==4
    for refl,amp,r in panels:
        assert np.array_equal(r['seed'],np.arange(start,start+12))
        assert all(np.isfinite(v).all() for v in r.values())
        for i,seed in enumerate(r['seed'].astype(int)):
            params,samples=setup(seed,refl=='True')
            tr=params(0);samples([tr],320)
            a,b,h=[params(j) for j in (.25,.5,.625)]
            assert all(not np.isclose(tr[0][:,None],op[0]).any() for op in (a,b,h))
            c,s=a;d,t=b
            _,_,y,x=samples([a,(-s*c,s)],2)
            assert np.allclose(x,y)
            _,_,y,x=samples([a,b,(-s*t*(t*c+d),s*t)],2)
            assert np.allclose(x,y)
            _,_,y,x=samples([a,b,(-t*d,t),(-s*c,s)],2)
            assert np.allclose(x,y)
            _,_,y,x=samples([a,b,(-s*t*(s*d+c),s*t)],2)
            differs=np.linalg.norm((y-x).reshape(64,-1),axis=1)>1e-7
            assert np.isclose(differs.mean(),r['noncommuting'][i])
print('Passed seed, finite value, shift separation, inverse, composition and order checks.')
