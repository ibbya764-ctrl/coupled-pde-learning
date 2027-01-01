"""After the held-out run. Eight held-out worlds (flipped), lesson of 20 problems, 200 quiet steps, other settings. Also: does stepping the local equation reach the solved state?"""
import numpy as np,pandas as pd,links
from multiprocessing import Pool
from links import *
V={'as run':{},'fade 1%':dict(fade=.01),'fade 4%':dict(fade=.04),'own level 0.7':dict(th=.7),'own level 0.9':dict(th=.9),'twice the jitter':dict(jitter=.1),'4 regions':{},'16 regions':{}}
def f(a):
    s,v=a;n=dict(zip(('4 regions','16 regions'),(4,16))).get(v,8);old=links.world;links.world=lambda se,l:old(se,l,n);_,pq,w=links.live(s,'flipped',20);links.world=old;R,sg,_=w;o=[]
    for k in('kept','none','stir','waves_own'):
        kw={a:b for a,b in V[v].items() if a=='fade' or k=='waves_own'};o.append(dict(setting=v,kind=k,e=score(system('links',likeness(quiet(pq,k,200,s,**kw)),w,None),(R,sg,np.random.default_rng([s,5])),12)[:,2].mean()))
    return o
if __name__=='__main__':
    with Pool(4) as p:d=pd.DataFrame(sum(p.map(f,[(s,v) for s in range(3001,3009) for v in V],chunksize=1),[]))
    print(d.pivot_table(index='setting',columns='kind',values='e',sort=False).round(2).to_string())
    _,pq,w=live(3001,'flipped',20);r=likeness(pq);c,sg=conduct(r),np.sign(r);y,at,z=problem(w);at,z=at[:32],z[:32];x=np.zeros(M);goal=settle(matrix(c,sg),at,z);dt=.02;pin=np.zeros(M);pin[at]=1/NOISE**2;tar=np.zeros(M);tar[at]=z
    for t in range(1,20001):
        d=np.zeros(M);np.add.at(d,A,c*(sg*x[B]-x[A]));np.add.at(d,B,c*(sg*x[A]-x[B]));x+=dt*(d-LEAK*x+pin*(tar-x))
        if t in(500,2000,20000):print('steps',t,'largest difference from the solved state',f'{np.abs(x-goal).max():.1e}')
