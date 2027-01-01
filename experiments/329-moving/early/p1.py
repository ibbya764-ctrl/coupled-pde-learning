"""Pilot 1, seeds 1601-1616. One law for the whole sheet (fast), many settings. python p1.py touches"""
import sys;sys.path.insert(0,'..')
import numpy as np,time
from multiprocessing import Pool
import world
from medium import Sheet,told
WIN=((0,4),(4,8),(8,15),(15,30),(30,45));T=int(sys.argv[1]) if len(sys.argv)>1 else 16
S={}
for b in(.0015,.005,.015,.05):
    for h in(.03,.1):S[f'quick born {b} shift {h}']=dict(arm='quick',born=b,shift=h)
for b in(.015,.05,.15):S[f'reset born {b}']=dict(arm='reset',born=b,shift=.01)
for h in(.01,.03,.06,.1):S[f'sheet shift {h}']=dict(shift=h)
for h in(.03,.06):S[f'sheet shift {h} no pull']=dict(shift=h,pull=False)
for f in(1e-5,1e-3):S[f'sheet shift .03 floor {f}']=dict(floor=f)
for j in(1.,4.):S[f'sheet shift .03 jolt {j}']=dict(jolt=j)
for j in(1.,4.):S[f'quick born .015 shift .03 jolt {j}']=dict(arm='quick',jolt=j)
S['shuffled']=dict(arm='shuffled');S['past_when']=dict(arm='past_when',shift=.01)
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
