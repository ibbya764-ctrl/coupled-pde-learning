"""Pilot only. Where should 32 touches go? Recognising from settling can be used for any choice of touches, because it asks how likely the readings are under each lesson.
typical: each lesson keeps only how alike neighbours usually were along and across, and the experience is settled through an even sheet of that kind."""
import sys;sys.path.insert(0,'.');sys.path.insert(0,'early')
from cues import *
def typical(h,v):r=np.r_[np.full(M,h),np.full(M,v)];return matrix(conduct(r),np.ones(LN))
def unit(S):C=np.linalg.inv(S);return C/np.diag(C).mean()
def ev(C,at,z):K=C[np.ix_(at,at)]+NOISE**2*np.eye(len(at));return -.5*(z@np.linalg.solve(K,z)+np.linalg.slogdet(K)[1])
def choose(policy,CA,CB,order,read,first=8,n=32):
    at=list(order[:first if policy!='random' else n]);rest=[i for i in order if i not in set(at)];rng=np.random.default_rng(order[:4])
    while len(at)<n:
        a=np.array(at)
        if policy=='disagree':
            g=0
            X=[]
            for C in(CA,CB):K=C[np.ix_(a,a)]+NOISE**2*np.eye(len(a));G=C[:,a]@np.linalg.inv(K);X.append((G@read[a],np.diag(C)-np.einsum('ij,ij->i',G,C[:,a])+NOISE**2))
            (ma,va),(mb,vb)=X;s=.25*((ma-mb)**2*(1/va+1/vb)+va/vb+vb/va-2);s[a]=-1;at+=list(np.argsort(-s)[:4])
        elif policy=='beside':
            i=at[len(at)%first];j=[int(SIDE[q,i]) for q in rng.permutation(4) if int(SIDE[q,i]) not in at];at.append(j[0] if j else next(i for i in order if i not in at))
    return np.array(at[:n])
def f(a):
    seed,last=a;H={};out=[]
    for sty in 'AB':
        t=[]
        for k in range(40):
            y,at,z=problem((layout(seed,sty,k//10),np.ones(M),np.random.default_rng([seed,k+40*(sty=='B'),7])));v=np.full(M,np.nan);v[at[:128]]=z[:128];m=~np.isnan(v[A]+v[B]);v=np.nan_to_num(v);p=v[A]*v[B];q=(v[A]**2+v[B]**2)/2-NOISE**2;t.append([p[:M][m[:M]].mean(),p[M:][m[M:]].mean(),q[m].mean()])
        h=np.mean(t,0);H[sty]=unit(typical(min(h[0]/h[2],.97),min(h[1]/h[2],.97)))
    cum={}
    for k in range(4):
        y,at,z=problem((layout(seed,'A' if last=='C' else 'B',100),np.ones(M),np.random.default_rng([seed,80+k,7])));read=np.empty(M);read[at]=z
        for p in('random','disagree','beside'):
            b=choose(p,H['A'],H['B'],at,read);l=ev(H['A'],b,read[b])-ev(H['B'],b,read[b]);cum[p]=cum.get(p,0)+l;right=H['A' if last=='C' else 'B'];x=right[:,b]@np.linalg.solve(right[np.ix_(b,b)]+NOISE**2*np.eye(32),read[b]);out.append(dict(policy=p,last=last,k=k+1,right=(cum[p]>0)==(last=='C'),err=np.sqrt(np.mean((x-y)**2))))
    return out
if __name__=='__main__':
    with Pool(4) as p:d=pd.DataFrame(sum(p.map(f,[(s,l) for s in range(1601,1665) for l in 'CD']),[]))
    print(d.groupby(['policy','last','k'],sort=False).right.mean().unstack(['last','k']).round(2));print(d.groupby('policy').agg(right=('right','mean'),err=('err','mean')).round(3));print(d[d.k==1].groupby('policy').right.mean().round(3))
