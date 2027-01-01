import numpy as np
def read(p):return np.genfromtxt(p+'.csv',names=True,dtype=None,encoding=None,delimiter=',')
def subset(z,s,m):
    start={'return':36,'drift':4,'long':80}.get(s,4)
    return z[(z['world']==s)&(z['model']==m)&(z['episode']>=start)]
def table(z):
    for s in np.unique(z['world']):
        print(s)
        for m in np.unique(z['model']):
            a=subset(z,s,m)
            if not len(a):continue
            v=a['error'].reshape(24,-1).mean(1)
            ref=subset(z,s,'six')['error'].reshape(24,-1).mean(1)
            ci=np.percentile(np.random.default_rng(21).choice(ref-v,(5000,24)).mean(1)*100,[2.5,97.5])
            print(m,round(100*v.mean(),4),round(a['bytes'].max()/1024,2),sum(v<ref),ci.round(3))
if __name__=='__main__':table(read('bench'))
