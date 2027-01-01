"""Pilot only. What keeps walls standing while the sheet stirs itself? Lesson of 60 problems, then 200 quiet steps."""
import sys;sys.path.insert(0,'.')
from links import *
import pandas as pd
from multiprocessing import Pool
C=dict(none=(0,0),light=(10,.06),heavy=(10,.3))
def f(a):
    s,life,pq,w,kind,fade,con,th,j=a;R,sg,_=w;same=R[A]==R[B];tr=np.where(same,sg[A]*sg[B],0);x=quiet(pq,kind,200,s,fade=fade,w=(R,sg,np.random.default_rng([s,8])),every=C[con][0],weight=C[con][1],th=th,jitter=j);r=likeness(x)
    return dict(life=life,kind=kind if kind!='waves' else f'waves {th} {j}',fade=fade,contact=con,err=score(system('links',r,w,None),(R,sg,np.random.default_rng([s,5])),10)[:,2].mean(),inside=(r*tr)[same].mean(),wall=np.abs(r[~same]).mean())
if __name__=='__main__':
    L=[]
    for s in(1601,1602,1603):
        _,pq,w=live(s,'flipped');L+=[(s,'flipped',pq,w,k,fa,c,th,j) for k,th,j in(('none',0,0),('stir',0,0),('waves',.5,.1),('waves',.5,.03),('waves',.65,.03)) for fa in(.01,.03) for c in C]
    with Pool(4) as p:d=pd.DataFrame(p.map(f,L))
    d.to_csv('early/scan.csv',index=False);print(d.groupby(['fade','kind','contact'],sort=False)[['err','inside','wall']].mean().unstack('contact').round(2).to_string())
