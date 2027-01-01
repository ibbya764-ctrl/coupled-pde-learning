from stats import *
import sys
d=load('consolidated')
for part in sys.argv[1:]:d+=load(part)
print('overall  first1 novel1 return1 second1 long1 return5')
for n in dict.fromkeys(r['method'] for r in d):
 print(n,np.round([np.mean(list(val(d,n,c,k).values())) for c,k in [('all',-1),('initial',1),('novel',1),('repeat',1),('second',1),('long',1),('repeat',5)]],2))
for a,b in [('independent','ring'),('corrected','coupled'),('growing','corrected'),('limited','corrected')]:
 diff(d,a,b,'repeat',1)
