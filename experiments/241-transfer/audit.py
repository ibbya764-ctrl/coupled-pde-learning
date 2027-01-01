from stats import *
a=read('stress/delay');b=read('stress/robust')
def scores(d,key):
 rows=[z for z in d if z['mode']==key]
 assert [int(z['seed']) for z in rows]==list(range(1,17))
 return np.array([list(z.values())[3:] for z in rows],float)*100
for m,n in [('known_delay','known_robust'),('infer_field','robust_field'),('infer_local','robust_local')]:
 x=scores(a,m);y=scores(b,n)
 assert np.allclose(x[:,0],y[:,0])
 print(m,x.mean(0),n,y.mean(0))
 compare(x[:,1:],y[:,1:])
