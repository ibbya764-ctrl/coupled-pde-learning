import sys;sys.path.insert(0,'..')
import numpy as np,world
from multiprocessing import Pool
from finding_1 import *
def f(j):
    seed,keep=j;d=world.life(seed);s=Finding(seed,keep=keep);out=[]
    n=len(d['at'])
    for i in range(0,n,100):
        q={k:v[i:i+100] for k,v in d.items() if k!='end'};e=s.live(q);h=((s.shapes>.5)==q['thing']).mean();out.append(f'{h:.2f}/{e.mean():.2f}/{s.front[0]-s.front[1]:+.0f}')
    return f'{seed} {keep} '+' '.join(out)
with Pool(4) as p:
    for l in p.imap(f,[(s,k) for k in(.95,.99) for s in range(1641,1647)]):print(l)
