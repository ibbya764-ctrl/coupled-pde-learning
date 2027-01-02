"""Checks made before any result. python test.py"""
import numpy as np
from senses import *
from relate import *
r=np.random.default_rng(1)
v=RGRAIN@r.normal(0,1,(P,2));assert abs(glide(glide(v,[.4,0]),[-.4,0])-v).max()<.05;assert np.allclose(glide(v,[1.,0]),np.roll(v,1,0),atol=.05);assert np.allclose(glide(glide(v,[0,.3]),[0,-.3]),v)
s=Ring();d=Sound.unfold(r,np.zeros((3,2)));s.live(dict(d,at=d['at'][:,:0],z=d['z'][:,:0]));assert abs(s.m).max()==0
# traces: a small change of the law moves the picture as they say
a=Ring();a.live(Sound.unfold(r,np.zeros((5,2))));b=a.copy();c=a.copy();a.tr[:]=0;b.tr[:]=0;h=np.zeros(12);h[3]=1e-5;b.w=b.w+h;a.ahead();b.ahead();print('traces are off by',abs((b.m-a.m)/1e-5-a.tr@(h/1e-5)).max());assert abs((b.m-a.m)/1e-5-a.tr@(h/1e-5)).max()<1e-3
# the level above sees numbers only: the order of the numbers, their signs and how many make no difference to a relation
x=sequence(r,relation(r,9,1.),2,10,1.)
def run(x):
    a=Above()
    for y in x:a.step(y,.3)
    return a.belief()
assert np.allclose(run(x),run(-x[:,::-1]));g=run(x)[:K];k=g.argmax();print('true relation',np.round(relation(r,9,1.),2),'most believed',GA[k].round(2),GB[k].round(2))
# going down and up again returns the same
for S in(Wind,Sound):
    s,g,v=ordinary(S,1,10);u=g.up(s)[0];t=s.copy();g.set(t,u,.1);assert np.allclose(g.up(t)[0],u);assert np.allclose(g.s.parts(t)[0],g.s.parts(s)[0]);g.set(t,u+1,.1);assert np.allclose(g.up(t)[0],u+1)
print('all passed')
