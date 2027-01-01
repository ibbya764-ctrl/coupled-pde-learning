import csv,numpy as np
data=list(csv.DictReader(open('experiment.csv')))
rng=np.random.default_rng(210)
for k in ('rotation','stretch','rough'):
 def vals(mode):
    a=np.array([list(row.values())[3:] for row in data if row['kind']==k and row['mode']==mode],float)
    assert a.shape==(16,7)
    print(k,mode,a.mean(0).round(5))
    return a
 a,b,c,d,e,f=map(vals,['zero','prior','residual','adaptive','half','oracle'])
 for label,D in [('prior-residual',b-c),('residual-adaptive',c-d),('residual-half',c-e)]:
    print(label,'wave and map pp',np.round(100*D[:,:2].mean(0),4),'wave wins',sum(D[:,0]>0),'CI',np.percentile(100*D[rng.integers(16,size=(5000,16)),0].mean(1),[2.5,97.5]))
