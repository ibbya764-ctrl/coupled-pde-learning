"""Pilot 2: can each sense follow a law that keeps swinging, and does the relation survive the way up? python p2.py"""
import sys;sys.path.insert(0,'..')
import numpy as np,time
from senses_1 import *
from relate_1 import *
for sense in(Wind,Sound):
    r=np.random.default_rng(1653);s=sense.new(1653);X=[];t=time.time()
    for _ in range(30):                                                    # an ordinary life first: laws that hold for a while, with no rule from one to the next
        X.append(np.repeat(r.normal(0,.35,(1,sense.d)),8,0))
    d=sense.unfold(r,np.concatenate(X));e=s.live(d);w,V,mean,ways=sense.parts(s);ev=np.linalg.eigvalsh(ways)[::-1];print(sense.__name__,'error',e[300:].mean().round(3),'ms',round((time.time()-t)/len(e)*1000,2),'ways',ev[:5].round(4))
    g=Gate(sense,s,sense.d);c=[];U=[];Y=[]
    for i in range(6):
        rel=relation(r,10,1.);x=sequence(r,rel,sense.d,24);b=s.copy();y=[];q=sense.unfold(r,x,d['v'][-1]);er=[]
        for k in range(24):er.append(b.live({n:v[4*k:4*k+4] for n,v in q.items()}));u,sd=g.up(b);y.append(u)
        y=np.array(y);U.append(y[4:]);Y.append(x[4:]);f=np.linalg.lstsq(np.stack([y[5:-1].ravel(),y[4:-2].ravel()],1),y[6:].ravel(),rcond=None)[0];c.append(f)
    U,Y=np.concatenate(U),np.concatenate(Y);best=[np.corrcoef(Y[:-k or None].ravel(),(np.c_[U[k:],np.ones(len(U)-k)]@np.linalg.lstsq(np.c_[U[k:],np.ones(len(U)-k)],Y[:len(U)-k],rcond=None)[0]).ravel())[0,1].round(2) for k in range(3)]
    print('  error while swinging',np.mean(er[4:]).round(3),' reading sd it claims',sd.round(2),' true relation',np.round(rel,2),'read',np.round(np.mean(c,0),2),' law read against true law, 0/1/2 steps late',best)
