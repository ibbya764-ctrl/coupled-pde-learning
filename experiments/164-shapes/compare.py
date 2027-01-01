import csv,numpy as np
v=list(csv.DictReader(open('validation.csv')))
assert len(v)==96
r=np.random.default_rng(1980)
for cond in ['stay','leave']:
    arr=np.array([[float(a[k]) for k in ['pooled','project','selected','fraction']] for a in v if a['condition']==cond]).reshape(16,3,4)*100
    print(cond,arr.mean(0).round(2),arr.mean((0,1)).round(2))
    d=(arr[:,:,0]-arr[:,:,2]).mean(1)
    print('pooled minus selected 95%',np.percentile(r.choice(d,(5000,len(d))).mean(1),[2.5,97.5]))
c=list(csv.DictReader(open('composition.csv')))
assert len(c)==192
for h in ['1','2','4','8']:
    print(h,np.array([float(a['error'])*100 for a in c if a['h']==h]).reshape(16,3).mean(0).round(3))
s=list(csv.DictReader(open('mixed.csv')))
assert len(s)==144
for cond in ['stay','leave','mixed']:
    a=np.array([[float(row[k]) for k in ['pooled','project','global','local','fraction']] for row in s if row['condition']==cond]).reshape(16,3,5)*100
    assert np.isfinite(a).all()
    print(cond,a.mean((0,1)).round(3))
    d=(a[:,:,2]-a[:,:,3]).mean(1)
    print('global minus local 95%',np.percentile(r.choice(d,(5000,len(d))).mean(1),[2.5,97.5]))
