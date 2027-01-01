"""Just watching. What does a sheet do to itself if it is shut off from the world and lives in its own dreams? python watch.py out first last

After its life a sheet is shut in. Random places stir, and every place relives the course its law took over the last 400 moments, again and again. The sheet feels 16 places of that
dream each moment, as it did with the world, and learns from it as it always does. Nothing tells it that this is a dream.
  rest     nothing happens to it at all (so: the sheet as life left it)
  world    the same number of moments in the world instead
  dream    its own dreams
Then all three are tested alike. ways: how widely its laws have had to differ, along the four real kinds together and in all other ways. Measured from outside.
"""
import sys,numpy as np,pandas as pd
from multiprocessing import Pool
import world
from links import M,NOISE
from medium import Sheet,EVEN,LOUD,D,_ahead
from method import SIDE
from run import ARMS,PLAN,piece
from dream import look,twice,true,wrong
STIR=EVEN/np.sqrt((EVEN[0]**2).sum());LONG=400
def shut_in(s,laws,n,r):
    m=s.m.copy();F=np.empty((M,10));tr=np.zeros((M,2,D));v=np.empty((n,M,2));at=np.array([r.permutation(M)[:16] for _ in range(n)])
    for t in range(n):tr[:]=0;_ahead(m,laws[t%len(laws)],F,tr,SIDE,LOUD);m=m+np.sqrt(1-world.FRESH**2)*(STIR@r.normal(0,1,(M,2)));v[t]=m
    return dict(v=v,at=at,z=v[np.arange(n)[:,None],at]+r.normal(0,NOISE,(n,16,2)),since=np.ones(n,int))
def measure(s,seed,start):
    o=[]
    for pair in world.PAIRS:
        for i in range(2):
            q,(A,B),seen,v=world.trial(seed,pair,i,start,8,5);b=s.copy();laws=[]
            for t in range(16):b.live(piece(q,t,t+1));laws.append(b.w.copy())
            o.append(wrong(twice(look(seen),laws,10)[0],v[-1]))
    r=np.random.default_rng([seed,330,9]);e=[]
    for two in(False,True):
        x=[]
        for i in range(6):
            c=world.usual(r)
            if two:c=c+world.only((np.argmax(c)+1+r.integers(3))%4,r.uniform(world.LEAST,world.MOST))
            x.append(s.copy().live(world.unfold(start,r,[(c,15)],16))[4:].mean())
        e.append(np.mean(x))
    W=np.sort(np.linalg.eigvalsh(s.ways.mean(0)))[::-1];return dict(imagine=np.mean(o),awake_one=e[0],awake_two=e[1],first_four=W[:4].sum(),others=W[4:].sum(),fourth_over_fifth=W[3]/W[4],mean_law=np.sqrt((s.mean.mean(0)**2).sum()))
def f(seed):
    d=world.life(seed);s=Sheet(seed=seed,**ARMS['sheet']);n=len(d['at']);s.live(piece(d,0,n-LONG));laws=[]
    for t in range(n-LONG,n):s.live(piece(d,t,t+1));laws.append(s.w.copy())
    start=d['v'][-1];out=[dict(seed=seed,after='rest',moments=0,**measure(s,seed,start))];r=np.random.default_rng([seed,330,7]);a,b=s.copy(),s.copy();w=start
    for k in range(1,4):
        g=world.unfold(w,r,[(world.usual(r),40) for _ in range(20)],16);w=g['v'][-1];a.live(g);b.live(shut_in(b,laws,800,r))
        for x,name in((a,'world'),(b,'dream')):y=s.copy();y.mean[:]=x.mean;y.ways[:]=x.ways;out.append(dict(seed=seed,after=name,moments=800*k,**measure(y,seed,start)))   # same picture, same quick law; only what sank in differs
    return out
if __name__=='__main__':
    with Pool(4) as p:pd.DataFrame(sum(p.map(f,range(int(sys.argv[2]),int(sys.argv[3])+1),chunksize=1),[])).to_csv(sys.argv[1],index=False,float_format='%.5g')
