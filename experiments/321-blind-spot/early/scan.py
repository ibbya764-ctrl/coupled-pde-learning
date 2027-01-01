"""Pilot only. Width, strength and slowness of the fields. Run from the folder above: python -m early.scan"""
import pandas as pd,itertools
from multiprocessing import Pool
from sheet import live
G=[dict(g1=a,g2=b,w2=w,kappa=k) for a in(.1,.25) for b in(.05,.15,.3) for w in(6.,12.,40.) for k in(.0005,.0015,.005)]
def f(a):s,c,b,g=a;return {**live(s,c,b,'scan',**g),**g}
if __name__=='__main__':
    with Pool(2) as p:d=pd.DataFrame(p.map(f,[(s,c,b,g) for s in(1601,1602) for c,b in(('world',0),('drift',4),('drift',12),('nothing',0)) for g in G],chunksize=4))
    d['case']=d.change+d.blocks.astype(str);d.to_csv('early/scan.csv',index=False);t=d.groupby(['g1','g2','w2','kappa','case'])[['hit','healthy']].mean().unstack().dropna(axis=1,how='all');t['sum']=t[('healthy','world0')]+t[('hit','drift4')]+t[('healthy','drift4')];print(t.sort_values('sum').round(2).head(14).to_string());print(t.sort_values('sum').round(2).tail(4).to_string())
