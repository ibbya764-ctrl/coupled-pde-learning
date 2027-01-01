import csv,sys,numpy as np
from collections import defaultdict
D=defaultdict(list)
for r in csv.DictReader(open(sys.argv[1])):D[r['law'],float(r['rate']),int(r['passes']),r['when'],r['metric']].append(float(r['value']))
print('law rate passes | lean: practised, alone, 8 reversed | longest: practised, alone | sharpness: practised, alone | lean change alone, 95% interval')
for k in sorted({x[:3] for x in D}):
    g=lambda w,m:np.array(D[(*k,w,m)]);d=g('alone','lean')-g('practised','lean')
    i=np.random.default_rng(305).integers(len(d),size=(5000,len(d)))
    print(*k,'|',*[g(w,'lean').mean().round(2) for w in ('practised','alone','reversed')],'|',*[g(w,'longest').mean().round(1) for w in ('practised','alone')],'|',*[g(w,'sharp').mean().round(2) for w in ('practised','alone')],'|',d.mean().round(3),np.percentile(d[i].mean(1),[2.5,97.5]).round(3))
