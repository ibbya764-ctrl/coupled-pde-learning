from pulse import *
def report(name):
    data=list(csv.DictReader(open(name+'.csv')))
    for kind in ['1','0']:
        for m in dict.fromkeys(x['method'] for x in data):
            r=[x for x in data if x['kind']==kind and x['method']==m]
            if not r:continue
            def field(key):return np.array([float(x[key]) for x in r]).reshape(-1,4)
            print(kind,m,len(r)//4,'err',field('error').mean(0).round(3),'signed',field('signed').mean(0).round(3),'unstable',int(field('unstable')[:,0].sum()),'max',round(field('radius').max(),7))
if __name__=='__main__':report('results')
