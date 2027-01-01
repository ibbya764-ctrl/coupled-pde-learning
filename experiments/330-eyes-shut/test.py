"""Checks made before any result. python test.py"""
import numpy as np
import world
from world import move,only,GRAIN,M,FRESH
from dream import *
from medium import Sheet
from run import ARMS
r=np.random.default_rng(0);v=GRAIN@r.normal(0,1,(M,2));T,F_=only(2,.4),only(3,.4);A=only(0,.3)
c=np.array([.37,.5,.4,.3]);e=abs(move(move(v,[*c[:2],0,0]),[*-c[:2],0,0])-v).max();print('drifted there and back',e);assert e<1e-12
e=abs(move(move(v,only(3,.4)),only(3,-.4))-v).max();print('flattened and unflattened',e);assert e<1e-12
a,b=true(v,[T]*5+[F_]*5),true(v,[F_]*5+[T]*5);print('turn then flatten against flatten then turn, differ by',wrong(a,b));assert wrong(a,b)>.8
a,b=true(v,[A]*5+[T]*5),true(v,[T]*5+[A]*5);print('drift then turn against turn then drift, differ by',wrong(a,b));assert wrong(a,b)<1e-12
d,(a,b),seen,out=world.trial(1,'turn, flatten',0,v,8);x=out[-1];w=v*0
q=np.random.default_rng([1,16,330,1,0,8]);print('told, from a perfect look: wrong by',wrong(true(out[0]/1.,[a]*4+[b]*5),x));assert wrong(true(out[0],[a]*4+[b]*5),x)<1e-12
assert d['c'][:8].std(0).max()==0 and (d['c'][0]>0).sum()==1 and (d['c'][-1]>0).sum()==1
l=world.life(1617,stretches=45);print('kinds on at once in life, at most',(l['c']!=0).sum(1).max());assert (l['c']!=0).sum(1).max()==1
s=Sheet(**ARMS['sheet']);print('nothing seen, nothing learned: picture is',abs(run(s.m,[s.w]*10)).max());assert abs(run(s.m,[s.w]*10)).max()==0
p,dis=twice(v,[np.zeros((1,20))]*10,10);print('no law: picture stays, and agrees with itself',abs(p-v).max(),dis);assert abs(p-v).max()<1e-12 and dis==0
print('all passed')
