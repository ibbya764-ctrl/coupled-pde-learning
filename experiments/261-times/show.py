import numpy as np,csv,sys
def read(name):
    data={}
    for r in csv.DictReader(open(name+'.csv')):
        if int(r['phase'])==1:data.setdefault((r['kind'],r['mode']),[]).append(float(r['error'])*100)
    return {k:np.array(a).reshape(-1,9) for k,a in data.items()}
if __name__=='__main__':
    for k,a in read(sys.argv[1]).items():print(*k,a.mean(0).round(1))
