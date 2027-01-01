import sys;sys.path.insert(0,'.')
import numpy as np,pandas as pd
from links import *
F=float(sys.argv[1])
for life in('walls','flipped'):
    o=[];q=[]
    for s in(1601,1602,1603):
        a,r,w=live(s,life);o+=a;R,sg,_=w;same=R[A]==R[B];tr=np.where(same,sg[A]*sg[B],0)
        for kind in('kept','none','stir','still'):
            for steps in(20,60,200):
                rr=likeness(quiet(r,kind,steps,s,fade=F));e=score(system('links',rr,w,None),(R,sg,np.random.default_rng(s)));q.append(dict(kind=kind,steps=steps,err=e[:,2].mean(),inside=(rr*tr)[same].mean(),wall=np.abs(rr[~same]).mean()))
    d=pd.DataFrame(o);d['stage']=pd.cut(d.n,[0,1,5,10,20,40,60]);print(life);print(d.groupby(['arm','stage'],observed=True,sort=False).e32.mean().unstack().round(2));print(d[d.n>40].groupby('arm',sort=False)[['e8','e16','e32','e64']].mean().round(2));print(pd.DataFrame(q).groupby(['kind','steps'],sort=False).mean().round(2))
