import sys
from medium import *
SIG=.03;B=3;seeds=[1601,1602,1603]
P0=np.array([route(np.random.default_rng([s,1]),24) for s in seeds])
def lean(C,paths):
    """+1 if path sites listen only to the site before, -1 only to the site after."""
    out=[]
    for b,p in enumerate(paths):
        D=C[b].reshape(4,-1);f=[D[NB[:,p[k]]==p[k-1],p[k]][0]-D[NB[:,p[k]]==p[k+1],p[k]][0] for k in range(1,len(p)-1)]
        out.append(np.mean(f)/S)
    return np.array(out)
def alone(q,T,learn=True,tag=0,jit=True):
    g=[np.random.default_rng([s,77,tag]) for s in seeds]
    e0=np.stack([x.uniform(0,1,(N,N)) for x in g]);q2=Sheet(q.C,e0,q.dt,q.M,**q.p)
    for n in range(round(T/q.dt)):q2.step(learn=learn,noise=SIG*q.dt**.5*np.stack([x.normal(size=(N,N)) for x in g]) if jit else None)
    return q2
i=int(sys.argv[1]);law=[dict(eta=.5,habit=True),dict(eta=1.,habit=True),dict(eta=2.,habit=True),dict(eta=4.,habit=True)][i]
out=[]
for n in (2,8,32):
    q=Sheet(naive(B),**law);live(q,P0,passes=n);a=lean(q.C,P0).mean();m=lean(q.M,P0).mean()
    q=alone(q,3000.);ev=q.take()
    b=lean(q.C,P0).mean();pr=alone(q,1000.,learn=False,tag=1).take()
    z=alone(q,100.,jit=False);pz=alone(z,1000.,learn=False,tag=1).take();lz=np.mean([max([0,*runs(pz,w,P0[w])[:,0]]) for w in range(B)])
    lr=np.mean([max([0,*runs(pr,w,P0[w])[:,0]]) for w in range(B)])
    c=Sheet(q.C,None,.1,q.M,**q.p);R=P0[:,::-1];fl=[]
    for k in range(8):live(c,R,passes=1);fl.append(round(float(lean(c.C,P0).mean()),2))
    d=alone(c,100.,jit=False);fl.append(('quiet',round(float(lean(d.C,P0).mean()),2)))
    print(law,'passes',n,'lean',round(a,2),'slow',round(m,2),'| after 3000 alone',round(b,2),'slow',round(lean(q.M,P0).mean(),2),'longest',round(lr,1),'after quiet rest',round(lz,1),'| reversing',fl,flush=True)
