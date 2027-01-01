# A quick check made before the plan for E329. Small, and not evidence. One unbroken life: nobody says when the world switches.
# The quick law may always drift a little. The slow layer learns along which lines it has had to drift, and lets it drift along those.
import numpy as np,time
from multiprocessing import Pool
N=16;M=256;NOISE=.4;y,x=np.divmod(np.arange(M),N);R=.97;I=np.eye(2);J=np.array([[0,1.],[-1,0]])
k=np.minimum(np.arange(N),N-np.arange(N));g=np.exp(-k**2/2/1.8**2);g1=np.fft.ifft(np.maximum(np.fft.fft(g).real,1e-4)).real;g1/=g1[0]
S=np.outer(g1,g1)[(y[:,None]-y[None])%N,(x[:,None]-x[None])%N]+1e-4*np.eye(M);CH=np.linalg.cholesky(S);fx=np.fft.fftfreq(N)
def mover(c):
    ph=np.exp(-2j*np.pi*(fx[None,:]*c[0]+fx[:,None]*c[1]))[...,None];A=np.cos(c[2])*I+np.sin(c[2])*J
    return lambda v:np.fft.ifft2(np.fft.fft2(v.reshape(N,N,2),axes=(0,1))*ph,axes=(0,1)).real.reshape(M,2)@A
SIDE=np.stack([y*N+(x+1)%N,y*N+(x-1)%N,(y+1)%N*N+x,(y-1)%N*N+x])
def feat(m):return np.concatenate([m]+[m[s]-m for s in SIDE],1)
kh=2-2*np.cos(2*np.pi*np.fft.fftfreq(N));C=np.fft.ifft2(1/(.15+1.*kh[None,:]+1.*kh[:,None])).real;C=C/C[0,0];C=C[(y[:,None]-y[None])%N,(x[:,None]-x[None])%N];STEPS=4;U=.6
def run(m,W):
    F=0
    for _ in range(STEPS):f=feat(m);F=F+f/STEPS;m=m+f@W/STEPS
    return m,F
def mixture(r):c=np.zeros(3);on=r.permutation(3)[:r.integers(1,3)];c[on]=r.choice([-1,1],len(on))*r.uniform(.3,1,len(on))*U;return c
def life(a):
    w_,arm,T,h=a;r=np.random.default_rng([w_,T,21]);plan=[(mixture(r),int(r.integers(30,70))) for _ in range(50)]
    plan+=[(q.choice([-1,1],3)*q.uniform(.3,.6,3),50) for q in [np.random.default_rng([w_,T,22,i]) for i in range(10)]]          # ten stretches with all three at once, never met
    v=CH@r.normal(0,1,(M,2));m=np.zeros((M,2));P=1.;w=np.zeros(20);born=np.eye(20)*.05;Q=born.copy();Wm=np.zeros(20);Qs=born.copy();E=np.full((60,50),np.nan);mix=np.linalg.qr(np.random.default_rng([w_,5]).normal(0,1,(20,20)))[0];n=0
    for j,(c,L) in enumerate(plan):
        mv=mover(c)
        if arm=='told when':w=Wm.copy();Q=Qs.copy()
        for t in range(L):
            v=R*mv(v)+np.sqrt(1-R*R)*(CH@r.normal(0,1,(M,2)))                                       # the world moves on
            pred,F=(R*mv(m),None) if arm=='told what' else run(m,w.reshape(10,2))
            if t<50:E[j,t]=np.sqrt(np.mean((pred-v)**2))
            at=r.permutation(M)[:T];z=v[at]+r.normal(0,NOISE,(T,2));s=z-pred[at];P=np.clip(.9*P+.1*(np.mean(s*s)-NOISE**2),.05,1.)
            m=pred+P*C[:,at]@np.linalg.solve(P*C[np.ix_(at,at)]+NOISE**2*np.eye(T),s)
            if arm=='told what':continue
            f=F[at];D=np.zeros((2*T,20));D[:T,0::2]=f;D[T:,1::2]=f;G=Q@D.T@np.linalg.inv(D@Q@D.T+(NOISE**2+P)*np.eye(2*T));w=w+G@s.T.ravel();Q=Q-G@D@Q;Q=(Q+Q.T)/2
            n+=1;e=max(1/n,1/1500);d=w-Wm;Wm=Wm+e*d;Qs=Qs+e*(np.outer(d,d)-Qs)
            if arm=='no slow layer':Q=Q+h*born*.3
            if arm=='lines':Q=Q+h*(Qs+1e-4*np.eye(20))
            if arm=='lines rearranged':Q=Q+h*(mix@Qs@mix.T+1e-4*np.eye(20))
            if arm=='told when':Q=Q+1e-6*np.eye(20)
    return arm,T,h,E
if __name__=='__main__':
    t=time.time();J_=[('no slow layer',h) for h in(.003,.01,.03)]+[('lines',h) for h in(.01,.03,.1)]+[('lines rearranged',.03),('told when',0),('told what',0)]
    with Pool(4) as p:res=p.map(life,[(w,a,T,h) for T in(8,16) for a,h in J_ for w in range(6)],chunksize=1)
    B=[(0,4),(4,8),(8,15),(15,30),(30,50)]
    for T in(8,16):
        print(f'\n{T} touches. Moments since the world switched, unannounced',B,'| left: last ten mixtures of life. right: all three at once, never met')
        for a,h in J_:
            e=np.nanmean([E for b,c,d,E in res if b==a and c==T and d==h],0);print('  ',a.ljust(17),str(h).ljust(6),*[f'{np.nanmean(e[40:50,i:j]):6.2f}' for i,j in B],'  | ',*[f'{np.nanmean(e[50:,i:j]):6.2f}' for i,j in B])
    print(round(time.time()-t),'s')
