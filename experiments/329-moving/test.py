"""Checks made before any result. python test.py"""
import numpy as np
import world,medium
from world import move,GRAIN,M,NOISE
from links import matrix,settle,LN
from medium import Sheet,told,EVEN,_inverse,_ahead,D
from method import SIDE
r=np.random.default_rng(0);v=GRAIN@r.normal(0,1,(M,2))
for c in((.37,.5,.4,0),(0,0,0,.6)):c=np.array(c);e=abs(move(move(v,c),-c)-v).max();print('moved there and back, largest difference',e);assert e<1e-12
c=np.array([.3,.2,.4,0]);x=v.copy()
for _ in range(20):x=move(x,c)
d=dict(c=np.tile(c,(20,1)));u=v.copy()
for t in range(20):u=move(u,d['c'][t])
e=abs(u-x).max();print('true law, no noise, nothing new: forecast against world after 20 moments',e);assert e<1e-12
d=world.life(1601,stretches=2);s=Sheet(shift=.1);n=dict(d,at=d['at'][:,:0],z=d['z'][:,:0]);s.live(n);print('never touched, loudest place',abs(s.m).max());assert abs(s.m).max()==0
at=r.permutation(M)[:16];z=r.normal(0,1,16);P=.3;g=np.linalg.inv(matrix(np.ones(LN),np.ones(LN)))[0,0]
a=settle(matrix(np.ones(LN),np.ones(LN))*g/P,at,z);b=P*EVEN[:,at]@np.linalg.solve(P*EVEN[np.ix_(at,at)]+NOISE**2*np.eye(16),z);print('settling through links against the short form',abs(a-b).max());assert abs(a-b).max()<1e-9
Q=r.normal(0,1,(20,30));Q=Q@Q.T;V=np.empty((20,20));_inverse(Q.copy(),V,np.zeros((20,20)));print('inverse',abs(V-np.linalg.inv(Q)).max());assert abs(V-np.linalg.inv(Q)).max()<1e-9
w=r.normal(0,.1,(1,20));m=v.copy();F=np.empty((M,10));tr=np.zeros((M,2,D));_ahead(m,w,F,tr,SIDE,1e9);big=0
for j in range(20):
    a=v.copy();h=w.copy();h[0,j]+=1e-6;_ahead(a,h,F,np.zeros((M,2,D)),SIDE,1e9);big=max(big,abs((a-m)/1e-6-tr[:,:,j]).max())
print('traces against a real small change of law',big);assert big<1e-4
W=medium.WIDE;medium.WIDE=np.full((M,M),1/M);a=Sheet(shift=.1,floor=1e-3);x=a.live(d);medium.WIDE=W;b=Sheet(whole=True,shift=.1,floor=1e-3);y=b.live(d);print('places that share everything against one law for the sheet',abs(x-y).max());assert abs(x-y).max()<1e-6
print('all passed')
