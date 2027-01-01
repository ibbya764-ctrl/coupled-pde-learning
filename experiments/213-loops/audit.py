from stats import *
for name in ['loop','local']:
 a=read(name)
 for kind in ['rotation','stretch','rough']:
    def arr(mode):return np.array([list(z.values())[3:] for z in a if z['mode']==mode and z['kind']==kind],float)
    b=arr('baseline')
    if name=='loop':print(kind,'maximum absorbed RMS',arr('absorb')[:,3].max())
    else:
        assert np.allclose(b,np.array([list(z.values())[3:] for z in read('loop') if z['mode']=='baseline' and z['kind']==kind],float))
        print(kind,'largest absolute change in pp with half gain timestep',100*np.max(abs(arr('local')[:,0]-arr('localhalf')[:,0])))
rng=np.random.default_rng(216)
def m(mode):
 return np.array([list(z.values())[2:] for z in read('mixed') if z['mode']==mode],float)
for mode in ['baseline','diffuse','validated','local','permuted']:
 x=m(mode);d=100*(x[:,0]-m('local')[:,0])
 print(mode,x.mean(0),sum(d>0),np.percentile(d[rng.integers(16,size=(5000,16))].mean(1),[2.5,97.5]))
print('smooth gain greater',sum(m('local')[:,1]>m('local')[:,2]))
