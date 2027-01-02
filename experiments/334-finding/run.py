"""python run.py out.csv first last"""
import sys,time,numpy as np,pandas as pd
from multiprocessing import Pool
import world
from links import M
from medium import Sheet,Layers,told
from finding import *
from trust import blend,wrong
BEST=dict(keep=.98,lock=True,nudge=.06,slow=.3);EACH=3
def right(shapes,thing):
    """share of places on the right side, whichever side is called the thing. Judged moment by moment, and the same for a shape from another world"""
    h=((shapes>.5)==thing).mean(1);return np.maximum(h,1-h)
def f(seed,many=4):
    d=world.life(seed);S={'one law':Sheet(whole=True,seed=seed,**H),'wide':Sheet(seed=seed,**H),'narrow':Sheet(seed=seed,steps=4,**H),'two laws':Layers(seed,**H),'one guess':Finding(seed,**BEST),'guesses':Guesses(seed,many=many,**BEST),'shape stays':Finding(seed,carried=False,keep=.8),'border told':Finding(seed,border=True)};[s.live(d) for s in S.values()];_,m,P=told(d);out=[]
    h=right(S['guesses'].shapes,d['thing']);since=d['since'];n=len(h)//4                        # just watching: the life itself
    for j in range(4):out.append(dict(seed=seed,test='life',number=j,arm='guesses',side=h[j*n:(j+1)*n].mean(),side_early=h[j*n:(j+1)*n][since[j*n:(j+1)*n]<10].mean()))
    for name in('apart','alike','new','none'):
        for i in range(EACH):
            q=world.test(seed,'apart' if name=='none' else name,i,d['end'],things=1 if name=='none' else 2);B={k:s.copy() for k,s in S.items()};B['shape forgotten']=S['guesses'].copy().forget();B['hidden forgotten']=S['guesses'].copy().half();E={k:b.live(q) for k,b in B.items()}
            if name!='none':E['told']=told(q,m,P)[0]
            E['sheet (E332)']=wrong(blend(q,[B['wide'],B['narrow']])[0],q);E['sheet and guesses']=wrong(blend(q,[B['wide'],B['narrow'],B['guesses']])[0],q);o=world.test(seed+5000,'apart',i,d['end'])['thing']
            o=np.roll(o.reshape(-1,16,16),(5,9),(1,2)).reshape(-1,M)
            for k in('two laws','shape stays','shape forgotten'):E['sheet and '+k]=wrong(blend(q,[B['wide'],B['narrow'],B[k]])[0],q)
            for k,e in E.items():
                x={}
                if k in('one guess','guesses','shape stays','shape forgotten') and name!='none':h=right(B[k].shapes,q['thing']);c=right(B[k].shapes,o);x=dict(side=h[4:].mean(),side_early=h[4:15].mean(),chance=c[4:].mean())
                if k=='guesses' and name=='none':x=dict(size=np.minimum(B[k].shapes>.5,1).mean())
                out.append(dict(seed=seed,test=name,number=i,arm=k,early=e[4:15].mean(),late=e[15:].mean(),**x))
    return out
if __name__=='__main__':
    t=time.time()
    with Pool(4) as p:pd.DataFrame(sum(p.map(f,range(int(sys.argv[2]),int(sys.argv[3])+1),chunksize=1),[])).to_csv(sys.argv[1],index=False,float_format='%.5g')
    print('seconds',round(time.time()-t))
