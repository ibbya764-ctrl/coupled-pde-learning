from report import *
def compare(x,y):
    delta=x-y
    return np.round([x.mean(),y.mean(),delta.mean(),*np.percentile(delta[np.random.default_rng(297).integers(12,size=(5000,12))].mean(1),[2.5,97.5]),(delta>0).sum()],3)
for d in [0,1]:
    z,y,_=measurements(1,d,'frozen')
    for m in ['live','slow','random']:
        u,v,_=measurements(1,d,m)
        print(d,m,'current',compare(z[:,8:].mean(1),u[:,8:].mean(1)),'fresh',compare(y[:,-1],v[:,-1]))
q=read('diversity')
def data(m):
    rows=[r for r in q if r['mode']==m]
    assert len(rows)==12
    return np.array([[float(row[k]) for k in ['initial','error128','norm128','error256','norm256']] for row in rows])
for m in ['live','slow','dense_equal','dense','sparse_random','spread_random']:
    z=data(m)
    assert not z[:,-1].any()
    print(m,z.mean(0).round(3),compare(data('live')[:,1],z[:,1]))
for m in ['live','slow']:assert np.allclose(data(m)[:,1],measurements(1,1,m)[1][:,2])
