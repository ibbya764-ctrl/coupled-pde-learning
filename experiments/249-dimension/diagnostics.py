import numpy as np,csv
def load(f):return list(csv.DictReader(open(f+'.csv')))
p=load('probes');a=load('intrinsic')
for layout in ['bands','random']:
 rows=[r for r in p if r['layout']==layout]
 print(layout,'common_hit common_median output_hit natural_hit min_norm')
 print(np.mean(np.array([list(z.values())[4:] for z in rows],float),0))
for family in dict.fromkeys(z['family'] for z in p):
 print(family,'hidden, clean hidden, noisy input, clean input for 16 and 48')
 for k in ['16','48']:
    vals=[]
    for m in ['hidden','clean_hidden','raw','clean_raw']:
        sel=np.array([[r['median'],r['hit']] for r in a if r['k']==k and r['family']==family and r['mode']==m],float)
        assert len(sel)==48
        vals.extend([np.median(sel[:,0]),sel[:,1].mean()])
    print(k,np.round(vals,3))
