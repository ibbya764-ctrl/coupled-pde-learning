from continuous import *
import inspect
def variant(rhs):
    ns=globals().copy()
    exec(inspect.getsource(nonlinear).replace('.8*(K[...,None,None]**2*F-F@F.swapaxes(-1,-2)@F)',rhs),ns)
    return ns['nonlinear']
def check(seed):
    rows=[]
    for r,kind,label,ix,M,hide,score in data_for(seed):
        I,W=observe(hide,ix,M)
        r.random((12,2,256))
        for name,rhs in [('weak','.4*(K[...,None,None]**2*F-F@F.swapaxes(-1,-2)@F)'),('scalar','.8*(K[...,None,None]**2-.5*(F**2).sum((-1,-2),keepdims=True))*F'),('none','0')]:
            with np.errstate(over='ignore',invalid='ignore'):
                J,F,K,_=variant(rhs)(I,W)
                rows.append([seed,kind,label,name,*score(J,F),np.max(abs(F))])
    return rows
if __name__=='__main__':save(check,'sensitivity',head.replace('diagonal','peak'))
