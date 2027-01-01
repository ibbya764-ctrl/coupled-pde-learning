import csv,numpy as np
from predict import *
def load(path):
    a=list(csv.DictReader(open(path+'.csv')))
    return {m:np.array([list(row.values())[2:] for row in a if row['model']==m],float) for m in dict.fromkeys(row['model'] for row in a)}
def show(path):
    print('all switch next later stable  detected anticipated')
    for m,x in load(path).items():
        assert np.isfinite(x).all() and len(x)==16
        print(m,np.round(x.mean(0)*100,2))
if __name__=='__main__':show('results')
