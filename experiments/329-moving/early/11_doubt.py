# A quick check made before the plan for E329. Small, and not evidence. As before (every place its own law), with two repairs:
# the slow layer counts doubt as possible change (so it cannot talk itself into being rigid), and spread-out evidence is weighed by how far it spread.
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
ONE=np.zeros((M,M));ONE[np.arange(M)[None].repeat(4,0),SIDE]=.125;ONE[np.arange(M),np.arange(M)]=.5
def run(m,W):
    F=0
    for _ in range(STEPS):f=feat(m);F=F+f/STEPS;m=m+np.einsum('mf,mfo->mo',f,W)/STEPS
    return m,F
def mixture(r):c=np.zeros(3);on=r.permutation(3)[:r.integers(1,3)];c[on]=r.choice([-1,1],len(on))*r.uniform(.3,1,len(on))*U;return c
def patch(ev,lam):
    if ev>=99:return M
    s=0;w=0;B=np.linalg.matrix_power(ONE,ev);X=np.eye(M)
    for a in range(60):X=X@B;s+=lam**a*(X[0]**2).sum();w+=lam**a
    return w/s
def life(a):
    w_,arm,T,lam,ev=a;r=np.random.default_rng([w_,T,31]);plan=[((mixture(r),),int(r.integers(30,70))) for _ in range(30)]
    q=np.random.default_rng([w_,T,32]);plan+=[((q.choice([-1,1],3)*q.uniform(.3,.6,3),),45) for _ in range(6)]+[((mixture(q),mixture(q)),45) for _ in range(6)]
    B_=np.linalg.matrix_power(ONE,ev) if ev<99 else np.full((M,M),1/M);size=patch(ev,lam);FF=np.zeros((M,10,10));FT=np.zeros((M,10,2));W0=np.zeros(20);Qs=np.eye(20)*.05;v=CH@r.normal(0,1,(M,2));m=np.zeros((M,2));P=1.;W=np.zeros((M,10,2));E=np.full((42,45),np.nan);n=0
    for j,(c,L) in enumerate(plan):
        mv=[mover(i) for i in c];h=(x+r.integers(N))%N<N//2
        for t in range(L):
            u=mv[0](v) if len(c)==1 else np.where(h[:,None],mv[0](v),mv[1](v));v=R*u+np.sqrt(1-R*R)*(CH@r.normal(0,1,(M,2)));pred,F=run(m,W)
            if t<45:E[j,t]=np.sqrt(np.mean((pred-v)**2))
            at=r.permutation(M)[:T];z=v[at]+r.normal(0,NOISE,(T,2));s=z-pred[at];P=np.clip(.9*P+.1*(np.mean(s*s)-NOISE**2),.05,1.)
            m=pred+P*C[:,at]@np.linalg.solve(P*C[np.ix_(at,at)]+NOISE**2*np.eye(T),s)
            f=F[at];want=s+np.einsum('mf,mfo->mo',f,W[at]);FF*=lam;FT*=lam;FF[at]+=f[:,:,None]*f[:,None,:]/(NOISE**2+P);FT[at]+=f[:,:,None]*want[:,None,:]/(NOISE**2+P)
            FF=(B_@FF.reshape(M,-1)).reshape(FF.shape);FT=(B_@FT.reshape(M,-1)).reshape(FT.shape)
            if t%2==0:
                sl=arm=='lines';Pi=np.linalg.inv(Qs+1e-4*np.eye(20)) if sl else np.eye(20)/.05;b=(FT*size).reshape(M,20)+(Pi@W0 if sl else 0)
                H=np.zeros((1 if ev>=99 else M,20,20));n_=len(H);H[:,0::2,0::2]=FF[:n_]*size;H[:,1::2,1::2]=FF[:n_]*size;V=np.linalg.inv(H+Pi);w=np.einsum('mij,mj->mi',V,b[:n_]);w=np.broadcast_to(w,(M,20));W=w.reshape(M,10,2)
                n+=1;e=max(1/n,1/800);d=w-W0;W0=W0+e*d.mean(0);Qs=Qs+e*(d.T@d/M+V.mean(0)-Qs)
    return arm,T,lam,ev,E
if __name__=='__main__':
    t=time.time();J_=[('no slow layer',.97,99),('no slow layer',.97,1),('lines',.95,99),('lines',.95,2),('lines',.95,1),('lines',.9,99)]
    with Pool(4) as p:res=p.map(life,[(w,a,16,l,ev) for a,l,ev in J_ for w in range(4)],chunksize=1)
    B=[(0,4),(4,8),(8,15),(15,30),(30,45)]
    print('16 touches. Moments since the world switched',B,'\n| last mixtures of life | all three at once, never met | halves changing differently, never met')
    for a,l,ev in J_:
        e=np.nanmean([E for b,c,d,f,E in res if b==a and d==l and f==ev],0);print('  ',a.ljust(14),f'memory {l} evening {ev} patch {patch(ev,l):.0f}'.ljust(34),*[' '.join(f'{np.nanmean(e[i0:i1,i:j]):.2f}' for i,j in B)+'  | ' for i0,i1 in((22,30),(30,36),(36,42))])
    print(round(time.time()-t),'s')
