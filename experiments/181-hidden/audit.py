import csv,numpy as np
def read(f):return list(csv.DictReader(open(f+'.csv')))
h=read('history');e=read('results')
assert len(h)==160 and len(e)==192
for n in [1,2,3,4,5,6,8,12,16,24]:
    a=np.array([[float(v) for v in list(z.values())[2:]] for z in h if int(z['n'])==n])
    print(n,a.mean(0).round(6),round((1-a[:,0]).sum()*512),sum(a[:,0]==1))
for k in ['known','soft','hard','uniform']:
    v=np.array([[float(z['error']),float(z['difference'])] for z in e if z['mode']==k])
    print(k,100*v[:,0].mean(),v[:,1].max())
s=read('mixed')+read('online')
assert len(s)==64
for k in ['sparse','dense','shuffle','online']:
    a=np.array([[float(v) for v in list(z.values())[2:]] for z in s if z['method']==k])
    assert np.isfinite(a).all()
    print(k,a.mean(0).round(5),a[:,-2:].sum(0))
u=read('stress')
assert len(u)==16*18
for m in ['diversity','permanent','fading']:
    sub=[z for z in u if z['mode']==m]
    for n in sorted({int(z['n']) for z in sub}):
        a=np.array([[float(v) for v in list(z.values())[3:]] for z in sub if int(z['n'])==n])
        print(m,n,a.mean(0).round(5))
