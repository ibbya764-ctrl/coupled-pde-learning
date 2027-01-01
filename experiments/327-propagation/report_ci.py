import numpy as np
def ci(v):v=np.asarray(v,float);i=np.random.default_rng(327).integers(len(v),size=(5000,len(v)));return f'{v.mean():6.3f} [{np.percentile(v[i].mean(1),2.5):.3f}, {np.percentile(v[i].mean(1),97.5):.3f}]'
