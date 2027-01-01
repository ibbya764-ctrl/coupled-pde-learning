from distributed import *
from summary import load
for file,num in [('waves',432),('sequence',3456),('edges',6912),('confirm',10368),('adaptive',13824),('distributed',5760)]:
    v=load(file);assert len(v)==num and np.isfinite(v['error']).all()
    print(file,len(v))
r=np.random.default_rng(876)
x,y,d=r.normal(size=(3,16,16))
d=.15+.025*d
p,q=advance(x,y,d,4,True)
h=1e-6
assert np.allclose((advance(x,y,d+h,4)-advance(x,y,d-h,4))/(2*h),q,atol=1e-6)
z=guided(x,d,4)
assert abs(z.sum()-x.sum())<1e-10
# local integration commutes with a common spatial shift
mem=Trace(4);other=Trace(4)
for j in range(5):
    F=alternate(r,j%4,22,'matched')
    def call(mem,visible):
        m,_=mem.recall(visible,reinforce(visible));return roll(visible,m)
    pred=call(mem,F[:,:10])
    assert np.allclose(np.roll(pred,3,-1),call(other,np.roll(F[:,:10],3,-1)))
print('sensitivity, mass and spatial translation checks passed')
for world in ['matched','flux','analytic']:
    def get(m):return v[(v['model']==m)&(v['episode']>=4)&(v['world']==world)]['error'].reshape(24,12).mean(1)
    for m in ['none','central','0','32']:
        dif=100*(get(m)-get('4'))
        print(world,m,'minus four-step local (percentage points)',round(dif.mean(),4),np.percentile(r.choice(dif,(10000,24)).mean(1),[2.5,97.5]).round(4),'wins',sum(dif>0))
