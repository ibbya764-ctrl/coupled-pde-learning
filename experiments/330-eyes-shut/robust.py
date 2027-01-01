"""After the held-out run, its first twelve worlds. Places share one law here, for speed (run.py shows that the two do alike). python robust.py
Also one thing not in the protocol: three changes, one after another."""
import numpy as np
from multiprocessing import Pool
import world,dream
from world import only,FRESH,NOISE,GRAIN,M
from medium import Sheet
from dream import look,twice,run,course,true,wrong
S=dict(sheet=dict(shift=.1,floor=1e-3),quick=dict(arm='quick',born=.05,shift=.06,pull=True))
V={'as run':{},'8 touches':dict(T=8),'32 touches':dict(T=32),'second thoughts at once (0 later)':dict(later=0),'4 moments later':dict(later=4),'no fading':dict(fade=0.),'fades twice as readily':dict(fade=.5),'half the life':dict(n=22),
   'life held pairs too':dict(pairs=True),'quick, other settings (.1)':dict(born=.1),'quick, other settings (shift .03)':dict(qshift=.03)}
def life(seed,T,n,pairs):
    if not pairs:return world.life(seed,T,n)
    r=np.random.default_rng([seed,T,330,77]);L=[]
    for _ in range(n):
        c=np.zeros(4);on=r.permutation(4)[:r.integers(1,3)];c[on]=r.uniform(world.LEAST,world.MOST,len(on));L.append((c,int(r.integers(30,71))))
    return world.unfold(GRAIN@r.normal(0,1,(M,2)),r,L,T)
def f(a):
    seed,name,arm=a;x=V[name];T=x.get('T',16);o=dict(S[arm])
    if arm=='quick':o['born']=x.get('born',.05);o['shift']=x.get('qshift',.06)
    d=life(seed,T,x.get('n',45),x.get('pairs'));s=Sheet(whole=True,seed=seed,**o);s.live(d);dream.LATER=x.get('later',2);e=[];out={}
    def show(q):
        b=s.copy();L=[]
        for t in range(len(q['at'])):b.live({k:v[t:t+1] for k,v in q.items()});L.append(b.w.copy())
        return L
    for pair in world.PAIRS:
        for i in range(3):
            for shown in(8,20):q,_,seen,v=world.trial(seed,pair,i,d['v'][-1],shown,5,T);e.append(wrong(twice(look(seen),show(q),10,x.get('fade',.25))[0],v[-1]))
    out['two']=np.mean(e)
    if name=='as run':                                                     # three in a row
        r=np.random.default_rng([seed,330,3]);A,B,C=[],[],[]
        for i in range(8):
            k=r.permutation(4)[:3];c=[only(j,r.uniform(.25,.45)) for j in k];q=world.unfold(d['v'][-1],r,[(x_,12) for x_ in c],T);v=GRAIN@r.normal(0,1,(M,2));seen=v+r.normal(0,NOISE,v.shape);y=true(v,[c[0]]*5+[c[1]]*5+[c[2]]*5);L=show(q);m=look(seen)
            A.append(wrong(twice(m,L,15)[0],y));B.append(wrong(twice(m,L[::-1],15)[0],y));C.append(wrong(true(m,[c[0]]*5+[c[1]]*5+[c[2]]*5),y))
        out.update(three=np.mean(A),three_backwards=np.mean(B),three_told=np.mean(C))
    return seed,name,arm,out
def ci(v):v=np.asarray(v,float);b=v[np.random.default_rng(330).integers(len(v),size=(5000,len(v)))].mean(1);return f'{v.mean():6.3f} [{np.percentile(b,2.5):.3f}, {np.percentile(b,97.5):.3f}]'
if __name__=='__main__':
    R_=range(3601,3613)
    with Pool(4) as p:R={(s,n,a):o for s,n,a,o in p.map(f,[(s,n,a) for n in V for a in S for s in R_],chunksize=1)}
    g=lambda n,a,k:np.array([R[s,n,a][k] for s in R_]);print('two changes, shown 8 and 20, all pairs: how wrong the sheet is | quick minus sheet')
    for n in V:print('  ',n.ljust(36),round(g(n,'sheet','two').mean(),3),'|',ci(g(n,'quick','two')-g(n,'sheet','two')))
    print('\nthree changes in a row, each shown 12 and imagined 5');[print('  ',a.ljust(8),'its course',g('as run',a,'three').mean().round(3),' course backwards',g('as run',a,'three_backwards').mean().round(3),' told',g('as run',a,'three_told').mean().round(3)) for a in S]
