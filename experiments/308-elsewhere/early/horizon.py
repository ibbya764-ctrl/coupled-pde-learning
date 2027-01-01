"""Pilot only, run from this folder: how far should expectation run ahead of evidence? Seeds 1601-1604, rest 6000."""
import elsewhere as E
from multiprocessing import Pool
import numpy as np
from collections import defaultdict
FS=(0.,.5,.6,.7,.85,1.)
def f(s):
    E.ARMS={str(x):(1,'turn','local',1,x) for x in FS};return E.job(([s],6000,.1))
if __name__=='__main__':
    with Pool(4) as p:R=sum(p.map(f,range(1601,1605)),[])
    D=defaultdict(list)
    for r in R:D[r[1],r[3],r[4]].append((r[5],r[7]))
    for c in('same','moved','turned','mirrored','unrelated'):
        for x in FS:print(c,'fade',x,'prepared/false by pass',*['%.1f/%.1f'%tuple(np.mean(D[str(x),c,k],0)) for k in range(4)])
