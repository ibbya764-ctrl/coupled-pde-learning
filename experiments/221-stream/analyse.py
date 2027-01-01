import csv,numpy as np
data=list(csv.DictReader(open('scores.csv')))
assert len(data)==16*24
rng=np.random.default_rng(222)
for k in ['shared','mixed']:
 for t in ['transfer','compose']:
    rows=[a for a in data if a['task']==t and a['kind']==k]
    print(k,t,'state and wave %')
    def get(m):
        a=np.array([[float(r['state']),float(r['wave'])] for r in rows if r['mode']==m])*100
        assert a.shape==(16,2) and np.isfinite(a).all()
        return a
    for m in dict.fromkeys(a['mode'] for a in rows):
        print(m,get(m).mean(0).round(2))
    a,b=('global_fit','field') if t=='transfer' else ('sequential','learnt')
    diff=get(a)-get(b)
    print(a,'minus',b,'wins',(diff>0).sum(0),'paired CI',np.percentile(diff[rng.integers(16,size=(5000,16))].mean(1),[2.5,97.5],axis=0).round(2))
