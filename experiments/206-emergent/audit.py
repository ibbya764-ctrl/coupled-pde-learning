import csv,numpy as np
def read(f):
    return list(csv.DictReader(open(f+'.csv')))
def stats(file):
    s=read(file)
    for label in ['scatter','block']:
        d={}
        for k in dict.fromkeys(z['mode'] for z in s):
            a=np.array([[float(z[j]) for j in ['error','recovered','wrong','diagonal']] for z in s if z['mode']==k and z['label']==label]).reshape(16,3,4)
            assert np.isfinite(a).all()
            d[k]=a.mean(1)
            print(label,k,'error%, recovery%, wrong, sync',np.round(d[k].mean(0)*[100,100,1,1],4),'wave by type',np.round(a[:,:,0].mean(0)*100,2))
        r=np.random.default_rng(131)
        for name in list(d)[:-1]:
            dif=(d[name]-d[list(d)[-1]])[:,:2]*100
            print(name,'minus last 95%',np.percentile(dif[r.integers(16,size=(5000,16))].mean(1),[2.5,97.5],axis=0).round(3))
for f in ['field','activity']:stats(f)
