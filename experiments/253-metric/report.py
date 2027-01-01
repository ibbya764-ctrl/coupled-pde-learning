import numpy as np,csv
def read(name):return list(csv.DictReader(open(name+'.csv')))
def get(s,m,n):
    a=np.array([list(z.values())[3:] for z in s if z['method']==m and int(z['step'])==n],float)
    assert a.shape==(16,3) and np.isfinite(a).all()
    return a*100
def report():
    d=read('geometry')
    for k in ('16','48'):
        print('neighbours',k)
        for m in dict.fromkeys(z['mode'] for z in d):
            a=np.array([list(z.values())[5:] for z in d if z['k']==k and z['mode']==m],float).reshape(16,6,3,2)
            print(m,'median',np.median(a[:,:,:,0],(0,2)),'hit',np.round(a[:,:,:,1].mean((0,2)),3))
    s=read('switch')
    for n in [0,2,4,8,16,32,64,96]:
        print(n,'ungated adaptive frozen hard (total,new,remaining)')
        print(np.array([get(s,m,n).mean(0) for m in ['ungated','adaptive','frozen','hard']]).round(2))
    for n in [8,32,96]:
        diff=get(s,'ungated',n)-get(s,'adaptive',n)
        print(n,'ungated minus adaptive',diff.mean(0),np.percentile(diff[np.random.default_rng(254).integers(16,size=(5000,16))].mean(1),[2.5,97.5],axis=0))
if __name__=='__main__':report()
