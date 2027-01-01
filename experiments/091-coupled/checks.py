from joint import *
from summary import load
for f,n in [('weights',576),('operators',2592),('memory',3456),('regions',384),('refined',384),('preparation',24192),('limited',17280),('joint',17280)]:
 r=load(f)
 print(f,len(r))
 assert len(r)==n
 for name in r.dtype.names:
    if r[name].dtype.kind=='f':assert np.isfinite(r[name]).all()
r=load('joint')
for env in ['regular','reversal','random']:
 def get(m):return r[(r['environment']==env)&(r['method']==m)]['error'].reshape(24,-1).mean(1)
 diff=100*(get('flat')-get('habit'))
 print(env,'flat minus habit, pp',diff.mean(),np.percentile(np.random.default_rng(42).choice(diff,(5000,24)).mean(1),[2.5,97.5]),'wins',sum(diff>0))
# Perturb every observation after the first two. Candidate states must not change.
rng=np.random.default_rng(191)
P=projector(np.load('map.npz')['labels'])
W=np.load('procedures.npz')['run0']
v,u=generate(rng,1,1,P)
a,_=apply_bank(v,W,P)
v[:,2:]=rng.normal(size=v[:,2:].shape)
b,_=apply_bank(v,W,P)
assert np.array_equal(a,b)
# Alter late inferred IDs. Only later episodes can use them. Compare an entire replay.
import joint
orig=joint.apply_bank
count=0
def perturb(f,w,p):
 global count
 guess,ident=orig(f,w,p)
 if count==53:ident=(ident+1)%len(w)
 count+=1
 return guess,ident
original=joint.joint(1)
joint.apply_bank=perturb
altered=joint.joint(1)
mask=[i for i,x in enumerate(original) if x[1]=='regular' and x[2]<=53]
assert all(original[i][-1]==altered[i][-1] for i in mask)
print('Candidate-state and delayed-update tests passed')
