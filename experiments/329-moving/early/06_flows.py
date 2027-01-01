# A quick check made before the plan for E329. Small, and not evidence. Lessons as FLOWS: each lesson is a local law of change, and every awake lesson simply acts.
# Live with "drifts along", then with "arrows turn". Then meet worlds made of those two in other amounts: both, faster, backwards.
import numpy as np,time
from multiprocessing import Pool
N=16;M=256;NOISE=.4;y,x=np.divmod(np.arange(M),N);R=.97;I=np.eye(2);J=np.array([[0,1.],[-1,0]])
k=np.minimum(np.arange(N),N-np.arange(N));g=np.exp(-k**2/2/1.8**2);g1=np.fft.ifft(np.maximum(np.fft.fft(g).real,1e-4)).real;g1/=g1[0]
S=np.outer(g1,g1)[(y[:,None]-y[None])%N,(x[:,None]-x[None])%N]+1e-4*np.eye(M);CH=np.linalg.cholesky(S)
fx=np.fft.fftfreq(N)
def move(v,cx,cy,w):
    V=np.fft.fft2(v.reshape(N,N,2),axes=(0,1))*np.exp(-2j*np.pi*(fx[None,:]*cx+fx[:,None]*cy))[...,None];u=np.fft.ifft2(V,axes=(0,1)).real.reshape(M,2);return u@(np.cos(w)*I+np.sin(w)*J)
SIDE=np.stack([y*N+(x+1)%N,y*N+(x-1)%N,(y+1)%N*N+x,(y-1)%N*N+x])
def feat(m):return np.concatenate([m]+[m[s]-m for s in SIDE],1)                     # itself and how it differs from its four neighbours: 10 numbers
kh=2-2*np.cos(2*np.pi*np.fft.fftfreq(N));C=np.fft.ifft2(1/(.15+1.*kh[None,:]+1.*kh[:,None])).real;C=C/C[0,0];C=C[(y[:,None]-y[None])%N,(x[:,None]-x[None])%N]
STEPS=4
def run(m,W):
    F=0
    for _ in range(STEPS):f=feat(m);F=F+f/STEPS;m=m+f@W/STEPS
    return m,F
def settle(pred,at,z,P):
    s=z-pred[at];P=np.clip(.9*P+.1*(np.mean(s*s)-NOISE**2),.05,1.);return pred+P*C[:,at]@np.linalg.solve(P*C[np.ix_(at,at)]+NOISE**2*np.eye(len(at)),s),s,P
def season(r,c,n,T,W=None,L=None,told=None,mode='learn'):
    """mode learn: a fresh law from surprise. mix: how strongly each old lesson runs, from surprise. one: the same but only one may run, at the strength it was learned"""
    v=CH@r.normal(0,1,(M,2));m=np.zeros((M,2));P=1.;E=[];Q=np.eye(10)*.05;W=np.zeros((10,2)) if W is None else W;a=np.zeros(0 if L is None else len(L));H=np.eye(len(a))*.5;bad=np.ones(len(a)+1)
    for t in range(n):
        at=r.permutation(M)[:T];z=v[at]+r.normal(0,NOISE,(T,2))
        if mode=='told':pred=move(m,*c)*R;_,F=pred,None
        elif mode=='learn':pred,F=run(m,W)
        elif mode=='mix':
            pred,F=run(m,sum(ai*l for ai,l in zip(a,L)))
        elif mode=='one':
            ps=[run(m,l)[0] for l in L]+[R*m];bad=.85*bad+.15*np.array([np.mean((z-p[at])**2) for p in ps]);pred=ps[int(bad.argmin())]
        E.append(np.sqrt(np.mean((pred-v)**2)))
        new,s,P=settle(pred,at,z,P)
        if mode=='learn':
            f=F[at];G=Q@f.T@np.linalg.inv(f@Q@f.T+(NOISE**2+P)*np.eye(T));W=W+G@s;Q=(Q-G@f@Q)+1e-6*np.eye(10)
        if mode=='mix':
            D=np.stack([(F@l)[at].ravel() for l in L],1);G=H@D.T@np.linalg.inv(D@H@D.T+(NOISE**2+P)*np.eye(2*T));a=a+G@s.ravel();H=H-G@D@H+1e-4*np.eye(len(a))
        m=new;v=R*move(v,*c)+np.sqrt(1-R*R)*(CH@r.normal(0,1,(M,2)))
    return np.array(E),W,a
NEW={'both at once':(.5,0,.5),'along, faster':(.8,0,0),'along, backwards':(-.5,0,0),'both, one backwards':(.5,0,-.5),'turn, slower, and along':(.5,0,.25),'across (never met)':(0,.5,0)}
def f(a):
    w,T=a;r=np.random.default_rng([w,T]);out={};_,W1,_=season(r,(.5,0,0),200,T);_,W2,_=season(r,(0,0,.5),200,T)
    for name,c in NEW.items():
        sd=r.integers(1<<30)
        for arm in('afresh','one at a time','in any amount','told'):
            rr=np.random.default_rng(sd);out[name,arm]=season(rr,c,80,T,L=[W1,W2] if arm in('one at a time','in any amount') else None,mode={'afresh':'learn','one at a time':'one','in any amount':'mix','told':'told'}[arm])
    return T,out
if __name__=='__main__':
    t=time.time()
    with Pool(4) as p:res=p.map(f,[(w,T) for T in(8,16) for w in range(12)],chunksize=1)
    B=[(0,3),(3,6),(6,12),(12,25),(25,50),(50,80)]
    for T in(8,16):
        print(f'\n{T} touches a moment. Error on the next moment. Moments',B)
        for name in NEW:
            for arm in('afresh','one at a time','in any amount','told'):
                e=np.mean([o[name,arm][0] for b,o in res if b==T],0);print('  ',name.ljust(26),arm.ljust(14),*[f'{e[i:j].mean():6.2f}' for i,j in B],('  how strongly each came to run '+str(np.round(np.mean([o[name,arm][2] for b,o in res if b==T],0),2))) if arm=='in any amount' else '')
    print(round(time.time()-t),'s')
