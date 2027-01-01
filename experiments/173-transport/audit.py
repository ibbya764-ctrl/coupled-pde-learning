import csv,numpy as np
def read(f):return list(csv.DictReader(open(f+'.csv')))
r=read('flow')
assert len(r)==16*2*3*7
rng=np.random.default_rng(197)
for warp in [0,.65]:
    print('warp',warp,'affine translation local | paired affine minus local 95%')
    for h in ['1','4','8','16','-4','back','identity']:
        a=np.array([float(z['error'])*100 for z in r if float(z['warp'])==warp and z['steps']==h]).reshape(16,3)
        assert np.isfinite(a).all()
        d=a[:,0]-a[:,2]
        print(h,a.mean(0).round(3),np.percentile(rng.choice(d,(5000,16)).mean(1),[2.5,97.5]).round(3))
s=read('turns')
assert len(s)==16*2*4*8*4
for n in [.003,.035]:
    for gap in [0,.005,.02,.05]:
        a=np.array([[float(z['closed']),float(z['aligned'])] for z in s if float(z['gap'])==gap and float(z['noise'])==n]).reshape(-1,4,2)
        print(n,gap,'closed, aligned',a.sum(0).T)
w=read('waves')
assert len(w)==480
for k in ['covered','missing']:
    for h in ['1','4','8']:
        a=np.array([float(z['error'])*100 for z in w if z['coverage']==k and z['steps']==h]).reshape(16,5)
        assert np.isfinite(a).all()
        print(k,h,'unchanged affine displacement local privileged',a.mean(0).round(2))
