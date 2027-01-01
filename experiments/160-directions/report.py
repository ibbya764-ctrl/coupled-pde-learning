import numpy as np,csv,os
from collections import Counter
def load(f):return list(csv.DictReader(open(f+'.csv')))
e=load('errors')
assert len(e)==16*4*7 and all(np.isfinite(float(row['mean'])) for row in e)
print('rank transitions',Counter((len(m['B0']),len(m['B'])) for m in [np.load('model%d.npz'%i) for i in range(1,17)]))
rng=np.random.default_rng(110)
for test in ['speed','both','outside','noisy']:
    print(test)
    d={k:np.array([float(r['mean'])*100 for r in e if r['method']==k and r['test']==test]) for k in ['early','first','local','diffuse','pooled','ls','ridge']}
    for k,v in d.items():
        delta=v-d['diffuse']
        print(k,round(v.mean(),3),'delta 95%',np.percentile(rng.choice(delta,(5000,len(v))).mean(1),[2.5,97.5]).round(3))
    print('8 seed diffuse',d['diffuse'][:8].mean())
if os.path.exists('controls.csv'):
    c=load('controls')
    assert len(c)==32
    for mode in ['linked','cap']:
        s=[r for r in c if r['mode']==mode]
        print(mode, Counter((r['early'],r['final']) for r in s[::2]))
        for batch in ['speed','both']:print(batch,np.mean([float(r['error'])*100 for r in s if r['batch']==batch]))
