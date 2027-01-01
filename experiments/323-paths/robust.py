"""After the held-out run. Six held-out worlds under other settings. Error by problems 21-30 and in the life of nothing."""
import pandas as pd,paths;from multiprocessing import Pool
V={'as run':(3,.25),'one hidden pattern':(1,.25),'six hidden patterns':(6,.25),'twelve hidden patterns':(12,.25),'half private':(3,.5)}
def f(a):
    s,v,arm=a;paths.MODES,paths.PRIVATE=V[v];return [{**o,'setting':v} for o in paths.live(s,arm,'shared',**paths.ARMS[arm])]
if __name__=='__main__':
    with Pool(2) as p:d=pd.DataFrame(sum(p.map(f,[(s,v,a) for s in range(2901,2907) for v in V for a in('alone','trust','both_depths','notices','rearranged','told')],chunksize=1),[]))
    for n,a,b in(('problems 1-5',1,5),('problems 21-30',21,30),('return 61-65',61,65)):print('\n'+n);print(d[d.n.between(a,b)].pivot_table(index='setting',columns='arm',values='mean',sort=False).round(2).to_string())
