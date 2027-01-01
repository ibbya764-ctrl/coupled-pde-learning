from world import *
a=np.array([[[float(v) for v in r[3:]] for r in csv.reader(open('hard%d.csv'%i))] for i in range(12)]).reshape(12,60,7,4).mean(1)
print(a.mean(0))
for j in range(1,7):
 d=a[:,0,0]-a[:,j,0];print(j,d.mean(),np.quantile(d[np.random.default_rng(12).integers(0,12,(10000,12))].mean(1),[.025,.975]))
