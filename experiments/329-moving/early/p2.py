"""Pilot 2, seeds 1601-1616. Ways of letting go when corrections keep the same direction. python p2.py touches"""
import sys;sys.path.insert(0,'..')
import numpy as np,time
from multiprocessing import Pool
import world
from medium import Sheet,told
WIN=((0,4),(4,8),(8,15),(15,30),(30,45));T=int(sys.argv[1]) if len(sys.argv)>1 else 16
S={}
for b,h in((.05,.03),(.05,.1),(.015,.1)):S[f'quick born {b} shift {h}']=dict(arm='quick',born=b,shift=h)
for a in(.2,.5,1.):S[f'quick born .05 shift .03 agree {a}']=dict(arm='quick',born=.05,agree=a)
for y in(1.,3.,10.):S[f'quick born .015 shift .03 yields {y}']=dict(arm='quick',born=.015,yields=y)
S['reset born .05']=dict(arm='reset',born=.05,shift=.01)
for h in(.01,.03,.06):S[f'sheet shift {h}']=dict(shift=h)
for h in(.01,.03):
    for a in(.2,.5,1.):S[f'sheet shift {h} agree {a}']=dict(shift=h,agree=a)
for h in(.01,.03):
    for y in(1.,3.,10.):S[f'sheet shift {h} yields {y}']=dict(shift=h,yields=y)
S['sheet shift .01 agree .5 yields 3']=dict(shift=.01,agree=.5,yields=3.)
def f(seed):
    d=world.life(seed,T);q={(k,i):world.test(seed,k,i,d['v'][-1],T) for k in world.TESTS for i in range(4)};o={}
    def win(e):return [e[i:j].mean() for i,j in WIN]
    _,m,P=told(d)
    for k in world.TESTS:o['told',k]=np.mean([win(told(q[k,i],m,P)[0]) for i in range(4)],0)
    for n,a in S.items():
        s=Sheet(whole=True,seed=seed,**a);s.live(d)
        for k in world.TESTS:o[n,k]=np.mean([win(s.copy().live(q[k,i])) for i in range(4)],0)
    return o
if __name__=='__main__':
    t=time.time()
    with Pool(4) as p:R=p.map(f,range(1601,1617),chunksize=1)
    print(f'{T} touches. Error by moments since the switch {WIN}')
    for k in world.TESTS:
        print(k)
        for n in ['told',*S]:print('  ',n.ljust(34),*[f'{x:.3f}' for x in np.mean([r[n,k] for r in R],0)])
    print(round(time.time()-t),'s')
