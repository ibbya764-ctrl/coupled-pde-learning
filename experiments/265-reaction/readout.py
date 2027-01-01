import numpy as np,csv,sys
def read(name):
    data={}
    for r in csv.DictReader(open(name+'.csv')):
        if r['phase']=='1':
            key=(r['kind'],r['mode'],float(r['D']),float(r['gain']))
            data.setdefault(key,[]).append([float(r[k]) for k in ['error','alignment','spread','base']])
    return {k:np.array(v).reshape(-1,9,4) for k,v in data.items()}
if __name__=='__main__':
    for k,v in read(sys.argv[1]).items():
        print(*k,np.round(v.mean(0)[[0,3,5,8],0]*100,1),v.mean(0)[-1,1:].round(2))
