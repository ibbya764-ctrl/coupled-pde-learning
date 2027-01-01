# A quick check made before the plan for E329. Small, and not evidence. Nobody tells the sheet which kinds of change exist. It lives through worlds that mix them.
# Each world shapes a quick law. A slow layer keeps what quick laws have in common, and along which lines they have had to differ.
import numpy as np,time
from multiprocessing import Pool
N=16;M=256;NOISE=.4;y,x=np.divmod(np.arange(M),N);R=.97;I=np.eye(2);J=np.array([[0,1.],[-1,0]])
k=np.minimum(np.arange(N),N-np.arange(N));g=np.exp(-k**2/2/1.8**2);g1=np.fft.ifft(np.maximum(np.fft.fft(g).real,1e-4)).real;g1/=g1[0]
S=np.outer(g1,g1)[(y[:,None]-y[None])%N,(x[:,None]-x[None])%N]+1e-4*np.eye(M);CH=np.linalg.cholesky(S);fx=np.fft.fftfreq(N)
def move(v,cx,cy,w):
    V=np.fft.fft2(v.reshape(N,N,2),axes=(0,1))*np.exp(-2j*np.pi*(fx[None,:]*cx+fx[:,None]*cy))[...,None];u=np.fft.ifft2(V,axes=(0,1)).real.reshape(M,2);return u@(np.cos(w)*I+np.sin(w)*J)
SIDE=np.stack([y*N+(x+1)%N,y*N+(x-1)%N,(y+1)%N*N+x,(y-1)%N*N+x])
def feat(m):return np.concatenate([m]+[m[s]-m for s in SIDE],1)
kh=2-2*np.cos(2*np.pi*np.fft.fftfreq(N));C=np.fft.ifft2(1/(.15+1.*kh[None,:]+1.*kh[:,None])).real;C=C/C[0,0];C=C[(y[:,None]-y[None])%N,(x[:,None]-x[None])%N];STEPS=4
def run(m,W):
    F=0
    for _ in range(STEPS):f=feat(m);F=F+f/STEPS;m=m+f@W/STEPS
    return m,F
def world(r,c,n,T,W0,Q0,told=False):
    v=CH@r.normal(0,1,(M,2));m=np.zeros((M,2));P=1.;E=[];w=W0.copy();Q=Q0.copy()
    for t in range(n):
        at=r.permutation(M)[:T];z=v[at]+r.normal(0,NOISE,(T,2))
        if told:pred=move(m,*c)*R
        else:pred,F=run(m,w.reshape(10,2))
        E.append(np.sqrt(np.mean((pred-v)**2)));s=z-pred[at];P=np.clip(.9*P+.1*(np.mean(s*s)-NOISE**2),.05,1.)
        m=pred+P*C[:,at]@np.linalg.solve(P*C[np.ix_(at,at)]+NOISE**2*np.eye(T),s)
        if not told:
            f=F[at];D=np.zeros((2*T,20));D[:T,0::2]=f;D[T:,1::2]=f;G=Q@D.T@np.linalg.inv(D@Q@D.T+(NOISE**2+P)*np.eye(2*T));w=w+G@s.T.ravel();Q=Q-G@D@Q+1e-6*np.eye(20)
        v=R*move(v,*c)+np.sqrt(1-R*R)*(CH@r.normal(0,1,(M,2)))
    return np.array(E),w
U=.6
def mixture(r):
    c=np.zeros(3);on=r.permutation(3)[:r.integers(1,3)];c[on]=r.choice([-1,1],len(on))*r.uniform(.3,1,len(on))*U;return c      # one or two of three kinds at a time, never all three
TEST={'two together':(.5,0,.5),'all three together (never met)':(.5,-.5,.5),'one, backwards':(-.5,0,0),'faster than ever met':(0,.9,0),'nothing changes':(0,0,0)}
def life(a):
    w,T,n=a;r=np.random.default_rng([w,T,5]);W0=np.zeros(20);Q0=np.eye(20)*.05;ends=[];cs=[];out={}
    born=(W0.copy(),Q0.copy())
    for j in range(n+1):
        if j in(5,20,n):
            W=np.array(ends);W0=W.mean(0);Z=W-W0;Q0=Z.T@Z/len(W)+1e-4*np.eye(20)
            for name,c in TEST.items():
                rr=[np.random.default_rng([w,T,9,i]) for i in range(3)]
                if j==5:out['fresh',name]=world(rr[0],c,50,T,*born)[0];out['told',name]=world(rr[1],c,50,T,*born,told=True)[0]
                out[j,name]=world(np.random.default_rng([w,T,9,0]),c,50,T,W0,Q0)[0]
        if j<n:c=mixture(r);cs.append(c);ends.append(world(r,c,60,T,*born)[1])
    return T,out,np.array(ends),np.array(cs)
def parts(W,K=3,it=400):
    """few awake at once: turn the axes until as few as possible are in use (fastICA, no knowledge of the hidden kinds)"""
    Z=W-W.mean(0);u,s,vt=np.linalg.svd(Z,full_matrices=False);X=u[:,:K]*np.sqrt(len(W));r=np.random.default_rng(0);B=np.linalg.qr(r.normal(0,1,(K,K)))[0]
    for _ in range(it):
        Y=X@B;B2=X.T@(Y**3)/len(W)-3*B;a,_,b=np.linalg.svd(B2);B=a@b
    return X@B,s
if __name__=='__main__':
    t=time.time();n=40
    with Pool(4) as p:res=p.map(life,[(w,T,n) for T in(8,16) for w in range(8)],chunksize=1)
    B=[(0,3),(3,6),(6,12),(12,25),(25,50)]
    for T in(8,16):
        print(f'\n{T} touches a moment. Error on the next moment in a new world. Moments',B)
        for name in TEST:
            for arm in('fresh',5,20,n,'told'):
                e=np.mean([o[arm,name] for b,o,_,_ in res if b==T],0);print('  ',name.ljust(31),(f'after {arm} worlds' if isinstance(arm,int) else arm).ljust(16),*[f'{e[i:j].mean():6.2f}' for i,j in B])
    print('\nDo the lines along which its laws have differed match the hidden kinds (along, across, turning)? spread along its first six lines, then best match of its own three parts to each kind')
    for T in(8,16):
        for b,_,W,c in [q for q in res if q[0]==T][:4]:
            Y,s=parts(W);cc=np.abs(np.corrcoef(Y.T,c.T)[:3,3:]);print('  ',T,np.round(s[:6],2),'parts x kinds',np.round(cc,2).tolist())
    print(round(time.time()-t),'s')
