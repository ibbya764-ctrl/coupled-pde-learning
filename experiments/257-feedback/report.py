import csv,numpy as np
def read(f):return list(csv.DictReader(open(f+'.csv')))
r=read('results');d=read('distance')
def scores(kind,mode,phase=1,t=80,rate=.14,field='error'):
    data=d if mode=='dist' else r
    rows=[x for x in data if x['kind']==kind and int(x['phase'])==phase and int(x['t'])==t and x.get('mode','dist')==mode and float(x.get('rate',x.get('temp')))==rate]
    assert [int(x['seed']) for x in rows]==list(range(11,27))
    return np.array([float(x[field]) for x in rows])*100
def compare(x,y):
 delta=x-y
 ci=np.percentile(delta[np.random.default_rng(258).integers(16,size=(5000,16))].mean(1),[2.5,97.5])
 return np.round([delta.mean(),*ci,(delta>0).sum()],3)
if __name__=='__main__':
 for k in ['bands','patches','uniform']:
    print(k,'first final, second at 8 16 32 80, second final minus adaptive, 95% interval and wins')
    cases=[('fixed',.14),('learn',.14),('mean',.14)]
    if k!='uniform':cases+=[('fixed',v) for v in (0,.01,.02,.05,.1)]+[(m,.14) for m in ['oracle','frozen','shuffle']]
    for m,v in cases+[('dist',v) for v in [.12,.25,.5,1,2,3,4,6,10,20]]:
        a=np.array([scores(k,m,p,t,v) for p,t in [(0,80),(1,8),(1,16),(1,32),(1,80)]])
        print(m,v,a.mean(1).round(3),compare(a[-1],scores(k,'learn')))
    if k!='uniform':
        for m in ['fixed','learn','oracle','frozen']:
            print(m,'edge interior within across',np.round([scores(k,m,field=h).mean() for h in ['edge','interior','same','different']],2))
        print('after boundary moves',np.round([[scores(k,'learn',t=t,field=h).mean() for h in ['same','different']] for t in [0,4,8,16,32,48,80]],2))
