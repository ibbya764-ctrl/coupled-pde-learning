from online import *
def read(name):return list(csv.DictReader(open(name+'.csv')))
a=read('returns');b=read('fresh')
def select(table,k,d,m):
    return [x for x in table if int(x['twist'])==k and int(x['shock'])==d and x['mode']==m]
def measurements(k,d,m):
    t=select(a,k,d,m);q=select(b,k,d,m)
    assert [int(x['seed']) for x in q]==list(range(1301,1313))
    assert [int(x['seed']) for x in t]==np.repeat(np.arange(1301,1313),32).tolist()
    return np.array([float(x['error']) for x in t]).reshape(12,-1),np.array([[float(x[str(h)]) for h in [0,64,128,256]] for x in q]),np.array([float(x['norm']) for x in t]).reshape(12,-1)
if __name__=='__main__':
    for k in [1,0]:
        for d in [1,0]:
            for m in ['frozen','live','slow','scalar','random']:
                z,y,n=measurements(k,d,m)
                print(k,d,m,np.array([z[:,:8].mean(),z[:,8:].mean(),z[:,-1].mean(),*y.mean(0),n.max()]).round(2))
