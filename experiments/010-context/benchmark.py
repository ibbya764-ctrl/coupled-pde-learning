"""Separate direction classification benchmark. No simulated speed for these controls."""
import numpy as np,csv
rows=[]
for seed in range(12):
 with open('cycle%d_0.04.csv'%seed) as f:
    test=[r for r in csv.DictReader(f) if r['model']=='fast']
 models=[{} for _ in range(5)]
 value=0
 for r in test:
    a,b,c=[int(r[k]) for k in ['first','second','third']]
    sign=1 if (b-a)%3==1 else -1
    target=1 if r['actual']=='3' else -1
    scores=[float(r['correct'])]
    for model,key in zip(models,[a,b,c,(a,b,c),sign]):
        prev=model.get(key,0)
        scores.append((1+np.sign(prev)*target)/2)
        model[key]=.7*prev+.3*target
    scores.append((1+np.sign(value*sign)*target)/2)
    value=.7*value+.3*target*sign
    rows.append([seed,r['step'],*scores])
with open('classification.csv','w') as f:
 w=csv.writer(f);w.writerow('seed step field first second third whole_order parity signed_scalar'.split());w.writerows(rows)
q=np.array(rows,float)
print('all',q[:,2:].mean(0))
print('stable',q[q[:,1]%32>=12,2:].mean(0))
