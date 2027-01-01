"""After the held-out run. Eight held-out worlds, other settings of the competition. Error of earned on first meetings, domains 9 to 16."""
import pandas as pd;from multiprocessing import Pool;from relations import *
V={'as run':{},'sharper':dict(sharp=2.),'softer':dict(sharp=.5),'trust slow':dict(carry=.2),'trust fast':dict(carry=.9)}
def f(a):s,k,v=a;return [{**o,'kind':k,'setting':v} for o in live(world(s,k),'earned',**V[v])]
if __name__=='__main__':
    with Pool(2) as p:d=pd.DataFrame(sum(p.map(f,[(s,k,v) for s in range(2801,2809) for k in KINDS for v in V]),[]))
    print(d[d.domain>=8].pivot_table(index='setting',columns='kind',values='first',sort=False).round(2).to_string())
