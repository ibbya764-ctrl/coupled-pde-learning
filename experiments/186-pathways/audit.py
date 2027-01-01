import csv,numpy as np
def load(f):return list(csv.DictReader(open(f+'.csv')))
s=load('pathways');assert len(s)==112
def avg(rows,k):
    a=np.array([[float(z[i]) for i in ['precision','recall','single','double','error']] for z in rows if z['method']==k])
    assert a.shape==(16,5) and np.isfinite(a).all()
    print(k,(100*a.mean(0)).round(3))
    return a[:,-1]
a={k:avg(s,k) for k in dict.fromkeys(z['method'] for z in s)}
assert np.allclose(a['independent'],avg(load('online'),'online'))
a['sparse']=avg(load('mixed'),'sparse')
rng=np.random.default_rng(197)
for k,h in [('independent','feedback'),('feedback','replay'),('independent2','replay'),('replay','sparse')]:
    d=(a[k]-a[h])*100
    print(k,'minus',h,np.percentile(rng.choice(d,(5000,16)).mean(1),[2.5,97.5]).round(3))
c=load('completion');assert len(c)==144
t={}
for k in dict.fromkeys(z['mode'] for z in c):
    a=np.array([[float(z[i]) for i in ['source','destination','hidden_source','hidden_destination']] for z in c if z['mode']==k])
    assert np.isfinite(a).all() and len(a)==16
    print(k,(a.mean(0)*100).round(3));t[k]=a
for key in ['blank','miswired','replay_forward']:
    d=(t[key]-t['replay'])*100
    print(key,'minus replay',np.percentile(d[rng.integers(16,size=(5000,16))].mean(1),[2.5,97.5],axis=0).round(3))
