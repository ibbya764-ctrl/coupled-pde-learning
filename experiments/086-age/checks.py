from damping import *
from report import read
x,y,d=np.random.default_rng(536).normal(size=(3,16,16));d=.2+.03*d;h=1e-6
v,a,b=evolve(x,y,d,4,.9,True)
assert np.allclose(a,(evolve(x,y,d+h,4,.9)-evolve(x,y,d-h,4,.9))/(2*h),atol=1e-7)
assert np.allclose(b,(evolve(x,y,d,4,.9+h)-evolve(x,y,d,4,.9-h))/(2*h),atol=1e-7)
assert np.allclose(evolve(x,y,d,12,1),advance(x,y,d,12))
for f in ['bench','growing','confirm_age','packed','damping','transfer']:
 z=read(f);assert np.isfinite(z['error']).all()
 print(f,len(z))
z=read('confirm_age');assert np.array_equal(z['error'][z['model']=='growing'],read('packed')['error'])
from memory import Age
M=Age()
for i in range(1,101):
 M.store(np.full((16,16),.23))
 assert sum(n for n,v in M.cells)==i
 assert np.allclose(sum(v.sum(0) for n,v in M.cells),i)
print('Sensitivities, undamped limit, age mass and lossless replay checks passed')
