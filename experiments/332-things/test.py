"""Checks made before any result. python test.py"""
import numpy as np,world
from medium import *
d=world.life(1,stretches=2);k=d['thing'];print('share of the sheet that is the thing',k.mean().round(2));assert .25<k.mean()<.55
s=Sheet(shift=.1,floor=1e-3);e=s.live(dict(d,at=d['at'][:,:0],z=d['z'][:,:0]));print('never touched, loudest',abs(s.m).max());assert abs(s.m).max()==0
a=Sheet(shift=.1,floor=1e-3);b=Sheet(shift=.1,floor=1e-3);x=a.live(d);y=b.live(dict(d,care=np.ones(d['at'].shape)));assert (x==y).all()
W=Sheet(whole=True,shift=.1,floor=1e-3).live(d);P=Sheet(shift=.1,floor=1e-3,near=np.full((M,M),1/M),steps=0);import medium;w=medium.WIDE;medium.WIDE=np.full((M,M),1/M);z=P.live(d);medium.WIDE=w;print('sharing everything against one law',abs(W-z).max());assert abs(W-z).max()<1e-6
f=d['end'];q=world.unfold(np.random.default_rng(0),[(np.zeros(4),np.zeros(4),3)],32,2,f);assert (q['thing'][0]==q['thing'][-1]).all()
q=world.unfold(np.random.default_rng(0),[(np.array([1,0,0,0.]),np.zeros(4),3)],32,2,dict(f,gone=np.zeros(2)));print('thing moved one place a moment, places that differ from a plain shift',(np.roll(q['thing'][0].reshape(16,16),2,1).ravel()!=q['thing'][2]).sum());assert (np.roll(q['thing'][0].reshape(16,16),2,1).ravel()!=q['thing'][2]).sum()<8
print('all passed')
