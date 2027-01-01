from dimension import *
d=list(csv.DictReader(open('validation.csv')))
for layout in ['bands','random']:
 print(layout,'hit median rank error loose tight')
 for name in ['field','shrink','refine','ridge']:
    v=np.array([list(x.values())[5:] for x in d if x['mode']==name and x['layout']==layout],float).reshape(16,6,6)
    print(name,np.round(v.mean((0,1)),4))
    if name=='shrink':
        print('by family',np.round(v.mean(0),3))
        a=v.mean(1)
        print('hit and error 95% CI',np.percentile(a[np.random.default_rng(250).integers(16,size=(5000,16))].mean(1)[:,[0,3]],[2.5,97.5],axis=0))
