import numpy as np
def load(name):return np.genfromtxt(name+'.csv',names=True,delimiter=',',dtype=None,encoding=None)
if __name__=='__main__':
 w=load('waves')
 for noise in [0,.02]:
    for m in np.unique(w['model']):
        v=w[(w['noise']==noise)&(w['model']==m)]
        print(noise,m,np.round([x.mean() for x in v['error'].reshape(12,3).T],4))
 s=load('sequence')
 for n in [10,20]:
    for m in np.unique(s['model']):
        v=s[(s['visible']==n)&(s['model']==m)&(s['episode']>=4)]
        print(n,m,np.round([v['error'].mean(),v['map_error'].mean(),v['size'].max(),v['new'].sum(),*[v['error'][v['type']==k].mean() for k in range(4)]],4))
