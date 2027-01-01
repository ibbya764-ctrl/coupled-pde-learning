import numpy as np
r=np.genfromtxt('results.csv',delimiter=',',names=True,dtype=None,encoding=None)
print(r.dtype.names[5:])
for a in ['same','inside','short','long','speed','detail','noise']:
 for b in ['fixed','nearest','linear','log','loggain','sparse','local','adaptive']:
    z=r[(r['scenario']==a)&(r['method']==b)]
    if len(z):print(a,b,np.round([z[n].mean()*100 for n in r.dtype.names[5:]],3))
