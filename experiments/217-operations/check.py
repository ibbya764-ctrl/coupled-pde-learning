import csv,numpy as np
r=np.random.default_rng(221)
for name,k,a,b in [('out','shear','joint','pooled'),('more','mixed_orth','adaptive','joint'),('more','mixed_orth','adaptive','pooled'),('more','mixed_shear','adaptive','pooled')]:
 data=list(csv.DictReader(open(name+'.csv')))
 def val(m):return np.array([float(z['pair']) for z in data if z['task']==k and z['mode']==m])
 diff=100*(val(b)-val(a))
 print(k,b,'minus',a,diff.mean(),sum(diff>0),np.percentile(diff[r.integers(16,size=(5000,16))].mean(1),[2.5,97.5]))
