import numpy as np
def read(s):return np.genfromtxt(s+'.csv',names=True,dtype=None,delimiter=',',encoding=None)
def delta(x,y):
 v=100*(x-y)
 print('reduction pp',v.mean().round(3),'paired interval',np.percentile(np.random.default_rng(7342).choice(v,(5000,len(v))).mean(1),[2.5,97.5]).round(3),'wins',int(sum(v>0)))
if __name__=='__main__':
 for key,count in [('local',384),('validation',720),('finaltest',960),('anticipate',10368)]:
    r=read(key);print(key,len(r));assert len(r)==count and np.isfinite(r['error']).all()
 for env in ['regular','random','reversal']:
    def result(m):return r[(r['model']==m)&(r['environment']==env)]['error'].reshape(24,48).mean(1)
    print(env,'persistent vs adaptive');delta(result('persistent'),result('adaptive'))
    print(env,'flat vs adaptive');delta(result('flat'),result('adaptive'))
 r=read('finaltest')
 for cond in np.unique(r['condition']):
    def get(m,d=1,b=0):return r[(r['method']==m)&(r['condition']==cond)&(r['dt']==d)&(r['adjust']==b)]['error']
    print(cond,'one vs two');delta(get('one'),get('two'))
    print(cond,'shallow vs two');delta(get('shallow'),get('two'))
    if cond=='standard':
        for d in [.5,2.]:print(d,'retiming');delta(get('two',d),get('two',d,1))
 z=np.load('example.npz')
 for M in z.values():
    assert np.allclose(M.sum(1),1) and np.allclose(M,M.T) and M.min()>-1e-10
 print('diffusion matrix checks passed')
