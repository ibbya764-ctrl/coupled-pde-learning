import csv,numpy as np
def read(f):return list(csv.DictReader(open(f+'.csv')))
r=np.random.default_rng(13)
s=read('fields')
assert len(s)==16*3*4*7
methods='global hard direct memory reaction diffuse adaptive'.split()
print(methods)
for cond in ['stay','leave','halves','mixed','all']:
    a=np.array([float(z['error'])*100 for z in s if cond=='all' or z['condition']==cond]).reshape(16,-1,7).mean(1)
    assert np.isfinite(a).all()
    print(cond,a.mean(0).round(3))
    for j in [0,1,4,5]:
        diff=a[:,j]-a[:,-1]
        print(methods[j],'- adaptive',np.percentile(r.choice(diff,(5000,16)).mean(1),[2.5,97.5]).round(3))
l=read('links')
assert len(l)==16*4*3*3
for n in [.003,.035]:
    for gap in [0,.02]:
        for w in [.25,.5,1.]:
            a=np.array([[float(z['static']),float(z['temporal'])] for z in l if float(z['noise'])==n and float(z['gap'])==gap and float(z['width'])==w]).reshape(16,3,2)
            assert np.isfinite(a).all() and np.all(a[:,:,0]==a[:,0:1,0])
            print(n,gap,w,'static closed',sum(a[:,0,0]<2),'loop reflect shuffle closed',(a[:,:,1]<2).sum(0),'median',np.median(a[:,:,1],0).round(2))
import collections
a=read('winding')
assert len(a)==384
for mode in sorted(set(z['mode'] for z in a)):
    print(mode,collections.Counter(z['result'] for z in a if z['mode']==mode))
    for n in [.003,.035]:
        for g in [0,.02]:
            print(n,g,collections.Counter(z['result'] for z in a if z['mode']==mode and float(z['noise'])==n and float(z['gap'])==g))
