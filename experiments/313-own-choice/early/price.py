"""Pilot only, run from this folder. Give the arm without a sense of alternatives its best fixed price. Seeds 1601-1604."""
import choice,pandas as pd
from multiprocessing import Pool
PS=(.02,.04,.06,.08,.1,.12,.15,.2)
def f(a):
    p,s=a;choice.PRICE=p;choice.ARMS={'fixed_price':('price',.9)};return [[p,*r] for r in choice.job((s,.1))]
if __name__=='__main__':
    with Pool(4) as p:R=sum(p.map(f,[(q,[1601,1602,1603,1604]) for q in PS],chunksize=1),[])
    d=pd.DataFrame(R,columns='price arm room seed moment kind thing prepared false error held changes'.split());d['net']=(d.prepared-d['false'])/7
    x=d[d.kind.str.startswith('exam')];l=d[~d.kind.str.startswith('exam')]
    print(x.groupby(['room','price']).net.mean().unstack().round(3).to_string());print(l.groupby(['room','price']).kind.apply(lambda k:(k=='lost').mean()).unstack().round(2).to_string())
