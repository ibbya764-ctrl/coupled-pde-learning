"""Pilot 5, seeds 1601-1616. With traces: ways of letting go. python p5.py touches"""
import sys;sys.path.insert(0,'..')
import numpy as np,time
from multiprocessing import Pool
import world
from medium import Sheet,told
WIN=((0,4),(4,8),(8,15),(15,30),(30,45));T=int(sys.argv[1]) if len(sys.argv)>1 else 16
def law_of(c):
    """the law a sheet settles on if this change goes on and half the sheet is felt"""
    c=np.array(c);r=np.random.default_rng([1,int(1e4*abs(c).sum())]);d=world.unfold(world.GRAIN@r.normal(0,1,(256,2)),r,[(c,250)],128);s=Sheet('quick',whole=True,born=.05,shift=.002);s.live(d);return s.path[150:].mean(0)
S={'quick .05 shift .06 pull':dict(arm='quick',born=.05,shift=.06,pull=True),'quick .05 shift .03 pull agree .5':dict(arm='quick',born=.05,shift=.03,pull=True,agree=.5),
   'sheet .06':dict(shift=.06),'sheet .06 pull':dict(shift=.06,pull=True),'sheet .1':dict(shift=.1)}
for fl in(1e-3,3e-3,1e-2):S[f'sheet .06 floor {fl}']=dict(shift=.06,floor=fl)
for a in(.5,1.):S[f'sheet .03 agree {a}']=dict(shift=.03,agree=a)
for y in(1.,3.):S[f'sheet .03 yields {y}']=dict(shift=.03,yields=y)
S['sheet .03 agree .5 floor .003']=dict(shift=.03,agree=.5,floor=3e-3)
def f(a):
    seed,G0,G=a;d=world.life(seed,T);q={(k,i):world.test(seed,k,i,d['v'][-1],T) for k in world.TESTS for i in range(4)};o={}
    def win(e):return [e[i:j].mean() for i,j in WIN]
    _,m,P=told(d)
    for k in world.TESTS:o['told',k]=np.mean([win(told(q[k,i],m,P)[0]) for i in range(4)],0)
    for n,a in S.items():
        s=Sheet(whole=True,seed=seed,**a);s.live(d)
        if n=='sheet .06':o['eig']=np.sort(np.linalg.eigvalsh(s.ways[0]))[::-1]
        if 'true' in n:
            W=G0+d['c'][:,:3]@G;s.mean[0]=W.mean(0);Z=W-W.mean(0);s.ways[0]=Z.T@Z/len(Z);o['eigtrue']=np.sort(np.linalg.eigvalsh(s.ways[0]))[::-1]
        for k in world.TESTS:o[n,k]=np.mean([win(s.copy().live(q[k,i],learn='true' not in n)) for i in range(4)],0)
    return o
if __name__=='__main__':
    t=time.time();G0=law_of([0,0,0,0.]);G=np.stack([(law_of(.4*np.eye(4)[k])-G0)/.4 for k in range(3)])
    with Pool(4) as p:R=p.map(f,[(s,G0,G) for s in range(1601,1617)],chunksize=1)
    print(f'{T} touches. Moments 5-8, 9-15, 16-30, 31-45 | ',list(world.TESTS))
    for n in ['told',*S]:print(n.ljust(32),' | '.join(' '.join(f'{x:.3f}'[1:] for x in np.mean([r[n,k] for r in R],0)[1:]) for k in world.TESTS))
    print('spread of laws along its first ways: learned',np.round(np.mean([r['eig'] for r in R],0)[:8],4));print(round(time.time()-t),'s')
