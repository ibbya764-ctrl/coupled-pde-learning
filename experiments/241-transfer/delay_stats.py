from stats import *
d=read('delay')
def result(m,n):
 v=np.array([list(r.values())[3:] for r in d if r['mode']==m and int(r['n'])==n],float)*100
 assert v.shape==(16,3) and np.isfinite(v).all()
 return v
for key,n in dict.fromkeys((x['mode'],int(x['n'])) for x in d):
 v=result(key,n)
 print(key,n,np.round(v.mean(0),3))
for m in ['infer_local','zero_delay','known_delay']:
 print(m,'minus inferred field');compare(result(m,13),result('infer_field',13))
