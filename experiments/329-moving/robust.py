"""After the held-out run, its first twelve worlds. Same mechanism, other settings. Places share one law here, for speed (run.py shows that the two do alike). python robust.py"""
import numpy as np
from multiprocessing import Pool
import world
from medium import Sheet,told
S=dict(shift=.1,floor=1e-3);Q=dict(arm='quick',born=.1,shift=.06,pull=True)
V={'as run':({},16,45,{}),'slower shift (.05)':({},16,45,dict(shift=.05)),'faster shift (.2)':({},16,45,dict(shift=.2)),'no trace':({},16,45,dict(traces=False)),'half the life':({},16,22,{}),'twice the life':({},16,90,{}),'4 touches':({},4,45,{}),'32 touches':({},32,45,{}),
   'two or three kinds at once in life':(dict(on=(2,4)),16,45,{}),'only one kind at a time in life':(dict(on=(1,2)),16,45,{})}
def f(a):
    seed,name,arm=a;w,T,n,x=V[name];on=w.get('on')
    def law(r):c=np.zeros(4);k=r.permutation(3)[:r.integers(*on)];c[k]=r.uniform(world.LEAST,world.MOST,len(k));return c
    d=world.life(seed,T,n,law if on else world.usual)
    if arm=='told':e,m,P=told(d)
    else:s=Sheet(whole=True,seed=seed,**{**(S if arm=='sheet' else Q),**({k:v for k,v in x.items() if arm=='sheet' or k=='traces'})});s.live(d)
    o={}
    for t in('three','new'):
        e=[]
        for i in range(4):q=world.test(seed,t,i,d['v'][-1],T);e.append((told(q,m,P)[0] if arm=='told' else s.copy().live(q))[4:15].mean())
        o[t]=np.mean(e)
    return seed,name,arm,o
def ci(v):v=np.asarray(v,float);b=v[np.random.default_rng(329).integers(len(v),size=(5000,len(v)))].mean(1);return f'{v.mean():6.3f} [{np.percentile(b,2.5):.3f}, {np.percentile(b,97.5):.3f}]'
if __name__=='__main__':
    with Pool(4) as p:R={(s,n,a):o for s,n,a,o in p.map(f,[(s,n,a) for n in V for a in('told','sheet','quick') for s in range(3501,3513)],chunksize=1)}
    for t in('three','new'):
        print(f'\n{t}, moments 5 to 15: quick minus sheet | share of the distance from quick to told that is closed')
        for n in V:g=lambda a:np.array([R[s,n,a][t] for s in range(3501,3513)]);q,s,o=g('quick'),g('sheet'),g('told');print('  ',n.ljust(36),ci(q-s),f'| {100*(q-s).mean()/(q-o).mean():.0f}%')
