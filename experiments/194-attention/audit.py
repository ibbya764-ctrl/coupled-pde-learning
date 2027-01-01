import numpy as np,csv
def load(f,n):
    rows=list(csv.DictReader(open(f+'.csv')))
    assert len(rows)==n
    results={}
    for cond in sorted(set(z['condition'] for z in rows)):
        print(f,cond,'error% double% updates single double skipped%')
        for m in dict.fromkeys(z['method'] for z in rows):
            a=np.array([[float(z[i]) for i in ['error','double','count','single_cost','double_cost','skipped']] for z in rows if z['condition']==cond and z['method']==m])
            assert a.shape==(16,6) and np.isfinite(a).all()
            results[cond,m]=a
            print(m,(a.mean(0)*[100,100,1,1,1,100]).round(3))
    return results
rng=np.random.default_rng(947)
def compare(d,c,a,b):
    x=100*(d[c,a][:,0]-d[c,b][:,0])
    print(c,a,'minus',b,x.mean().round(3),np.percentile(rng.choice(x,(5000,16)).mean(1),[2.5,97.5]).round(3))
d=load('stream',224)
for c in ['base','bad']:
    for k in ['none','adaptive','ordered','random','budget','error']:compare(d,c,k,'progress')
m=load('memory',176)
np.testing.assert_allclose(d['base','adaptive'][:,:3],m['base','exact'][:,:3])
for k in ['subset6','mix6','mix12','quant4','quant8','forced_self']:compare(m,'base',k,'exact')
p=load('pause',224)
for c in ['base','bad']:
 for k in ['short','long']:
    compare(p,c,k+'instant',k+'quiet')
    compare(p,c,k+'quiet','adaptive')
