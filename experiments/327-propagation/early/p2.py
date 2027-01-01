import sys;sys.path.insert(0,'.');sys.path.insert(0,'early')
from p1 import *
if __name__=='__main__':
    J=[(s,h,a,q) for s in range(1609,1621) for h in('ABCA','OBCA') for a,q in(('law',{}),('told',{}),('ring',{}),('ring',dict(learned=False)),('near',dict(new=3.5)),('settle',dict(fit=8.)),('settle',dict(fit=11.)),('settle_look',dict(fit=8.,looks=8)),('settle_look',dict(fit=8.,looks=4)))]
    with Pool(4) as p:d=pd.DataFrame(sum(p.map(f,J,chunksize=1),[]))
    for lo,hi in((1,1),(1,5),(1,10)):c=d[(d.season==3)&d.k.between(lo,hi)];print(lo,hi);print(c.groupby(['arm','set','history'],sort=False).e.mean().unstack().assign(gain=lambda x:x.OBCA-x.ABCA).round(3).to_string())
    print(d[(d.k==40)&(d.season==4)].groupby(['arm','set','history'],sort=False).lessons.mean().unstack().round(1).to_string());print(d.groupby(['arm','set'],sort=False)[['e','looked']].mean().round(3).to_string())
    print(d[d.arm!='law'].groupby(['arm','set','history','seed'],sort=False)[['used','style']].apply(purity).groupby(['arm','set','history'],sort=False).mean().unstack().round(2).to_string())
