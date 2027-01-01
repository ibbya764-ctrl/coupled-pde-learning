import numpy as np,csv,sys
for path in sys.argv[1:]:
 data=list(csv.DictReader(open(path+'.csv')))
 for task in dict.fromkeys(z['task'] for z in data):
    print(task,list(data[0])[3:])
    for mode in dict.fromkeys(z['mode'] for z in data if z['task']==task):
        a=np.array([list(z.values())[3:] for z in data if z['mode']==mode and z['task']==task],float)
        assert len(a)==16 and np.isfinite(a).all()
        print(mode,np.round(a.mean(0)*100,2))
