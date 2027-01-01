from experiment import *
from itertools import permutations
def expressions(act,m):
    out=[]
    for i,j,k in permutations(range(3)):
        a,b,c=m[i],m[j],m[k]
        out.extend((act(act(a,b),c),act(a,act(b,c))))
    return np.stack(out)
def test(seed):
    r,enc,dec=setup(seed+5000);rows=[]
    test=family(r,3*64,'new').reshape(3,8,8,2,2)
    probe=enc(test)
    for regime in ['ordinary','symmetric']:
        def exact(a,b):return b@a if regime=='ordinary' else (b@a+a@b)*.5
        actual=expressions(exact,test).reshape(12,64,4)
        for kind in ['circle','rich']:
            W=train(r,enc,kind,regime)
            def sim(x,y):return compose(W,x,y)
            internal=expressions(sim,probe).reshape(12,64,4)
            # Estimate relation over typical internal inputs, then check the strongest suspected violation.
            for i,j in zip(*np.triu_indices(12,1)):
                def gap(X):return norm(X[i]-X[j])/(.5*(norm(X[i])+norm(X[j]))+1e-10)
                g=gap(internal);h=gap(actual);ix=g.argmax()
                rows.append([seed,regime,kind,i,j,g.mean(),h.mean(),h[ix],h.mean(),h.max(),int(h.max()<1e-9)])
    return rows
if __name__=='__main__':save(test,'laws','seed regime train i j internal external active random best holds')
