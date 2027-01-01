import numpy as np
def load(s):return np.genfromtxt(s+'.csv',names=True,dtype=None,encoding=None,delimiter=',')
if __name__=='__main__':
 r=load('operators');w=load('weights');m=load('memory')
 for j in np.unique(w['scene']):
    a=w[(w['scene']==j)&(w['model']=='sparse')]
    print(j,np.array([[x[k] for k in w.dtype.names[3:]] for x in a]).mean(0).round(4))
 for v in ['normal','offset','nonlinear']:
    for k in np.unique(r['model']):
        a=r[(r['variant']==v)&(r['model']==k)]
        print(v,k,*[round(a[a['coarse']==c]['error'].mean()*100,3) for c in [0,1]])
 print('sizes',np.unique(m['size'],return_counts=True),np.unique(m['options']))
 for name in np.unique(m['model']):
    print(name,*[m[(m['model']==name)&(m['familiar']==t)]['error'].mean()*100 for t in [1,0]])
