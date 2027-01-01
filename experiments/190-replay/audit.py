import numpy as np,csv
def read(f):return list(csv.DictReader(open(f+'.csv')))
rng=np.random.default_rng(190)
def report(f):
    rows=read(f)
    assert len(rows)==112
    a={}
    for k in dict.fromkeys(z['method'] for z in rows):
        d=np.array([[float(v) for v in list(z.values())[3:]] for z in rows if z['method']==k])
        assert d.shape==(16,7) and np.isfinite(d).all()
        a[k]=d
        print(k,(d.mean(0)*[100,100,1,1,1,100,100]).round(3))
    if f=='clean':
        for k,h in [('none','feedback'),('ordered','replay')]:
            np.testing.assert_allclose(a[k][:,0],[float(z['error']) for z in read('pathways') if z['method']==h],atol=1e-10)
    for k in ['none','spread','matched','ordered','random','priority']:
        delta=(a[k][:,0]-a['adaptive'][:,0])*100
        print(k,'minus adaptive',round(delta.mean(),3),np.percentile(rng.choice(delta,(5000,16)).mean(1),[2.5,97.5]).round(3),'wins',(delta>0).sum())
for f in ['clean','bad']:
    print(f);report(f)
c=read('robust');assert len(c)==160
for cond in ['clean','bad']:
    d={}
    for k in ['adaptive','trim','defer','chunk','ordered']:
        a=np.array([[float(z[i]) for i in ['error','double','count','capped','cpu']] for z in c if z['condition']==cond and z['method']==k])
        assert a.shape==(16,5) and np.isfinite(a).all()
        d[k]=a
        print(cond,k,(a.mean(0)*[100,100,1,100,1000]).round(3))
    for k in ['trim','defer','chunk','ordered']:
        delta=100*(d[k][:,0]-d['adaptive'][:,0])
        print(k,'minus adaptive, 95%',np.percentile(rng.choice(delta,(5000,16)).mean(1),[2.5,97.5]).round(3))
