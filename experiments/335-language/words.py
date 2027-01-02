"""E335. Every sense grows its own words for how things change, and shared moments link them.

A word is what a few changes in a row look like together: how each number of the change goes with each number of the changes just before. It is learned by going together (Hebb), from the
sense's own life and in the sense's own numbers. Nothing in it can be compared with a word of another sense. Nobody says how many kinds of happening there are, or which one is on.
"""
import numpy as np
LONG=4
class Words:
    """many: places for words. Most stay empty or double"""
    def __init__(s,d,many=12,seed=0,own=.1):
        s.d=d;s.K=many;n=d*LONG;r=np.random.default_rng([seed,d,335]);s.r=r;s.C=np.empty((many,n,n));s.n=np.full(many,.5);s.pi=np.full(many,1/many);s.own=own
        for k in range(many):X=r.normal(0,1,(3*n,n));s.C[k]=np.eye(n)*.5+.5*X.T@X/3/n
        s.prior=s.pi.copy();s.make();s.begin()
    def copy(s):
        n=object.__new__(Words);n.__dict__.update({k:(v.copy() if isinstance(v,np.ndarray) else v) for k,v in s.__dict__.items()});n.begin();return n
    def make(s):
        """for every length of history, what each word expects next"""
        d=s.d;s.A=[];s.V=[];s.iV=[];s.ld=[]
        C=s.C+1e-3*np.eye(s.C.shape[1])
        for h in range(LONG):                                            # newest first: block 0 is next, blocks 1..h the history
            if h==0:A=np.zeros((s.K,d,0));V=C[:,:d,:d]
            else:H=C[:,d:d*(h+1),d:d*(h+1)];A=np.swapaxes(np.linalg.solve(H,C[:,d:d*(h+1),:d]),1,2);V=C[:,:d,:d]-A@C[:,d:d*(h+1),:d]
            s.A.append(A);s.V.append(V);s.iV.append(np.linalg.inv(V));s.ld.append(np.linalg.slogdet(V)[1])
    def begin(s):s.L=np.log(s.prior+1e-9);s.past=[]
    def hist(s):h=min(len(s.past),LONG-1);return h,(np.concatenate(s.past[::-1][:h]) if h else np.zeros(0))
    def step(s,y,noise=None):h,x=s.hist();e=y-s.A[h]@x;s.L=s.L-(np.einsum('ki,kij,kj->k',e,s.iV[h],e)+s.ld[h])/2;s.past.append(np.array(y))
    def belief(s):w=np.exp(s.L-s.L.max());return w/w.sum()
    def ahead(s):
        h,x=s.hist();w=s.belief();m=s.A[h]@x;e=w@m;v=np.trace(s.V[h],axis1=1,axis2=2)/s.d;return e,w@(v+(m**2).mean(1))-(e**2).mean()
    def learn(s,sharp=1.):
        """at the end of a stretch the words that served take it in"""
        w=s.belief()**sharp;w/=w.sum();Y=np.array(s.past);n=len(Y)-LONG+1;X=np.stack([np.concatenate([Y[t+LONG-1-j] for j in range(LONG)]) for t in range(n)]);c=X.T@X/n
        g=w/(s.n+w);s.C+=g[:,None,None]*(c-s.C);s.n=np.minimum(s.n+w,60);s.pi=s.pi+.02*(w-s.pi)
        s.make();return w
def grow(W,runs,seed=0):
    """childhood: live through runs of changes. A word nobody uses is given to the stretch that was foreseen worst"""
    bad=[];out=[]
    for i,Y in enumerate(runs):
        W.prior=(W.pi+.02)/(W.pi+.02).sum();W.begin();said=0
        for y in Y:
            l=W.L.max();a=np.logaddexp.reduce(W.L);W.step(y);said+=np.logaddexp.reduce(W.L)-a
        bad.append(said/len(Y))
        if i>20 and said/len(Y)<np.median(bad[-40:])-.5*np.std(bad[-40:]) and i%2==0:k=W.n.argmin() if W.n.min()<1 else W.pi.argmin();W.n[k]=.3;W.L[k]=W.L.max()+2
        out.append(W.learn())
    return np.array(out)
