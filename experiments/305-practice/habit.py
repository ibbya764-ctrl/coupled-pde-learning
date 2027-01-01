"""python habit.py out.csv first last [dt]. Does living alone strengthen what was lived, or anything at all?"""
import sys,csv,time
from multiprocessing import Pool
from medium import *
SIG=.03;L=24;STAGES=(0,2,8,24);RATES={'delta':(.1,.3),'habit':(.5,1.)}
def links(paths):
    """For each path: index of the link from the site before, and from the site after."""
    f=[[int(np.argmax(NB[:,p[k]]==p[k-1])) for k in range(1,L-1)] for p in paths]
    g=[[int(np.argmax(NB[:,p[k]]==p[k+1])) for k in range(1,L-1)] for p in paths]
    return np.array(f),np.array(g)
def lean(C,paths):
    f,g=links(paths);D=C.reshape(len(C),4,-1);b=np.arange(len(C))[:,None]
    return ((D[b,f,paths[:,1:-1]]-D[b,g,paths[:,1:-1]])/S).mean(1)
def alone(C,seeds,T,learn,dt,tag,**kw):
    g=[np.random.default_rng([s,77,tag]) for s in seeds];K=len(C)//len(seeds)
    q=Sheet(C,np.concatenate([np.stack([x.uniform(0,1,(N,N)) for x in g])]*K),dt,**kw)
    for _ in range(round(T/dt)):
        q.step(learn=learn,noise=np.concatenate([SIG*dt**.5*np.stack([x.normal(size=(N,N)) for x in g])]*K))
    return q.C,q.take()
def job(a):
    law,seeds,dt=a;B=len(seeds);rates=RATES[law];rows=[]
    P1=np.array([route(np.random.default_rng([s,1]),L) for s in seeds]);R=len(rates);P2=np.tile(P1,(R,1))
    kw=dict(habit=law=='habit')
    q=Sheet(naive(B*R),dt=dt,eta=np.repeat(rates,B)[:,None,None,None],**kw);C=[q.C.copy()]
    for a,b in zip(STAGES,STAGES[1:]):live(q,P2,passes=b-a,gap=60.);C.append(q.C.copy())
    C=np.concatenate(C);K=R*len(STAGES);PP=np.tile(P1,(K,1));eta=np.tile(np.repeat(rates,B),len(STAGES))[:,None,None,None]
    def put(when,C,ev=None):
        le=lean(C,PP);top=C.reshape(len(C),4,-1).max(1)/S
        for i in range(len(C)):
            m=dict(lean=le[i],sharp=top[i].mean())
            if ev is not None:m['longest']=max([0,*runs(ev,i,PP[i])[:,0]])
            rows.extend([law,rates[i//B%R],STAGES[i//(B*R)],seeds[i%B],when,k,float(v)] for k,v in m.items())
    put('practised',C,alone(C,seeds,1000.,False,dt,1)[1])
    C,_=alone(C,seeds,3000.,True,dt,2,eta=eta,**kw)
    put('alone',C,alone(C,seeds,1000.,False,dt,1)[1])
    q=Sheet(C,dt=dt,eta=eta,**kw);live(q,PP[:,::-1],passes=8,gap=60.);put('reversed',q.C)
    return rows
if __name__=='__main__':
    out,a,z=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);dt=float(sys.argv[4]) if len(sys.argv)>4 else .1
    s=list(range(a,z+1));h=(len(s)+1)//2;t=time.time()
    with Pool(4) as p:rows=sum(p.map(job,[(l,x,dt) for l in RATES for x in (s[:h],s[h:])]),[])
    with open(out,'w') as f:w=csv.writer(f);w.writerow('law rate passes seed when metric value'.split());w.writerows(rows)
    print('seconds',round(time.time()-t))
