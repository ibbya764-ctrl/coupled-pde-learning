"""Checks made before any result. python test.py"""
import numpy as np,world
from finding import *
d=world.life(1,stretches=2)
L=np.random.default_rng(0).normal(0,1,M);L=SPREAD[4]@L;F=np.fft.fft2(L.reshape(N,N));F[N//2]=0;F[:,N//2]=0;L=np.fft.ifft2(F).real.ravel()   # the finest ripple is dropped by world.move, by design
assert np.allclose(carry(L,(0,0)),L);assert np.allclose(carry(L,(1,0)),np.roll(L.reshape(N,N),1,1).ravel());assert np.allclose(carry(L,(0,1)),np.roll(L.reshape(N,N),1,0).ravel())
q=world.unfold(np.random.default_rng(1),[(np.array([.5,-.3,0,0]),)*2+(60,)],32,1);s=Sheet(whole=True,**H);s.live(q);print('true drift .5 -.3, read from the law',drift(s.w[0]).round(2));assert abs(drift(s.w[0])-[.5,-.3]).max()<.15
# a shape given at the start and carried by the true law stays the true shape
q=world.life(2,stretches=3);h=np.where(q['thing'][0],1.,-1.)
for t in range(1,len(q['at'])):h=carry(h,q['c'][t,0,:2])
print('a shape carried by the true law all along, share right',((h>0)==q['thing'][-1]).mean().round(3));assert ((h>0)==q['thing'][-1]).mean()>.9
# what a sheet expects at a moment does not depend on the touches of that moment or later
a=Guesses(1,keep=.98,lock=True,nudge=.06,slow=.3);b=a.copy();a=a.copy();z=d['z'].copy();z[20:]+=3;a.live({k:v[:21] for k,v in d.items() if k!='end'});b.live({k:v[:21] for k,v in dict(d,z=z).items() if k!='end'});assert np.allclose(a.pred,b.pred);assert not np.allclose(a.g[0].a[0].m,b.g[0].a[0].m)
# the truth about the thing is only used when told
x=Guesses(1,keep=.98,lock=True,nudge=.06,slow=.3);y=x.copy();x=x.copy();e=x.live(d);f=y.live(dict(d,thing=~d['thing'],c=d['c']*0));assert (e==f).all()
print('all passed')
