"""After the held-out run. Do the sheet's results depend on the chosen settings? Eight held-out worlds."""
import pandas as pd;from multiprocessing import Pool;import sheet
V={'as run':{},'wide field 20':dict(w2=20.),'wide field 80':dict(w2=80.),'narrow field 3':dict(w1=3.),'clock twice as slow':dict(kappa=.00025),'clock twice as fast':dict(kappa=.001),'weaker fields':dict(g1=.12,g2=.07)}
def f(a):s,c,b,v=a;return {**sheet.live(s,c,b,'whole',**V[v]),'setting':v}
if __name__=='__main__':
    with Pool(2) as p:d=pd.DataFrame(p.map(f,[(s,c,b,v) for s in range(2725,2733) for c,b in(('world',0),('drift',4),('drift',12)) for v in V]))
    d['case']=d.change+d.blocks.map(lambda b:f' {b/16:.0%}' if b else '');print(d.pivot_table(index='setting',columns='case',values=['hit','healthy'],sort=False).round(2).to_string())
