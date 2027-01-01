from learn import *
from connection import rel
def evaluate(seed):
    # diagnostic calibration only, map lab vectors into inferred basis
    r=np.random.default_rng(1830000+seed);m=np.load('model%d.npz'%seed)
    def E(d):
        x,y,*_=sample(r,np.full((16,16),1+d[0]),np.full((16,16),d[1]),.003)
        return infer(x,y,m['w'],m['B'],8).mean((0,1,2))
    R=np.stack([(E(d)-E(-d))/.3 for d in np.eye(2)*.15],axis=1)
    for kind in ['flat','curved']:
        f=np.load('normalized_'+kind+'.npz')
        h=f['holonomy'];true=R@f['reference']@np.linalg.inv(R)
        np.savez('scaled_checked_'+kind+'.npz',observed=h,expected=true)
        print(kind,'loop map error, distance of true loop map from identity',rel(h,true),rel(true,np.broadcast_to(np.eye(2),h.shape)))
if __name__=='__main__':evaluate(1)
