from summary import *
e=load('edges')
for s in ['prior','fresh','noisy','moving']:
 print(s)
 for m in ['local','global','one','smooth','edges','recall','average','integrated','oracle']:
    v=e[(e['split']==s)&(e['episode']>=4)&(e['model']==m)]
    print(m,np.round([v['error'].mean(),v['map_error'].mean(),v['reused'].mean(),*[v['error'][v['kind']==k].mean() for k in range(4)]],4))
