# A quick check made before the plan for E329. Small, and not evidence. Every place has its own law. Evidence evens out freely, or more readily between neighbours whose laws agree.
# Do places that move together come apart from places that move differently?
import numpy as np,time
from multiprocessing import Pool
N=16;M=256;NOISE=.4;y,x=np.divmod(np.arange(M),N);R=.97;I=np.eye(2);J=np.array([[0,1.],[-1,0]])
k=np.minimum(np.arange(N),N-np.arange(N));g=np.exp(-k**2/2/1.8**2);g1=np.fft.ifft(np.maximum(np.fft.fft(g).real,1e-4)).real;g1/=g1[0]
S=np.outer(g1,g1)[(y[:,None]-y[None])%N,(x[:,None]-x[None])%N]+1e-4*np.eye(M);CH=np.linalg.cholesky(S);fx=np.fft.fftfreq(N)
def mover(c):
    ph=np.exp(-2j*np.pi*(fx[None,:]*c[0]+fx[:,None]*c[1]))[...,None];A=np.cos(c[2])*I+np.sin(c[2])*J
    return lambda v:np.fft.ifft2(np.fft.fft2(v.reshape(N,N,2),axes=(0,1))*ph,axes=(0,1)).real.reshape(M,2)@A
SIDE=np.stack([y*N+(x+1)%N,y*N+(x-1)%N,(y+1)%N*N+x,(y-1)%N*N+x]);LA=np.r_[np.arange(M),np.arange(M)];LB=np.r_[SIDE[0],SIDE[2]]
def feat(m):return np.concatenate([m]+[m[s]-m for s in SIDE],1)
kh=2-2*np.cos(2*np.pi*np.fft.fftfreq(N));C=np.fft.ifft2(1/(.15+1.*kh[None,:]+1.*kh[:,None])).real;C=C/C[0,0];C=C[(y[:,None]-y[None])%N,(x[:,None]-x[None])%N];STEPS=4;U=.6
def spread(c):
    B=np.zeros((M,M));B[LA,LB]=.125*c;B[LB,LA]=.125*c;B[np.arange(M),np.arange(M)]=1-B.sum(1);return B
def run(m,W):
    F=0
    for _ in range(STEPS):f=feat(m);F=F+f/STEPS;m=m+np.einsum('mf,mfo->mo',f,W)/STEPS
    return m,F
def mixture(r):c=np.zeros(3);on=r.permutation(3)[:r.integers(1,3)];c[on]=r.choice([-1,1],len(on))*r.uniform(.3,1,len(on))*U;return c
def patch(ev,lam):
    if ev>=99:return M
    s=0;w=0;B=np.linalg.matrix_power(spread(np.ones(512)),ev);X=np.eye(M)
    for a in range(60):X=X@B;s+=lam**a*(X[0]**2).sum();w+=lam**a
    return w/s
def life(a):
    w_,arm,T,lam,ev=a;r=np.random.default_rng([w_,T,41]);q=np.random.default_rng([w_,T,42])
    plan=[((mixture(r),) if i%2 else (mixture(r),mixture(r)),int(r.integers(40,80))) for i in range(24)]+[((mixture(q),mixture(q)),90) for _ in range(6)]
    B1=np.linalg.matrix_power(spread(np.ones(512)),ev) if ev<99 else np.full((M,M),1/M);B_=B1;size=patch(ev,lam);FF=np.zeros((M,10,10));FT=np.zeros((M,10,2));W0=np.zeros(20);Qs=np.eye(20)*.05;v=CH@r.normal(0,1,(M,2));m=np.zeros((M,2));P=1.;W=np.zeros((M,10,2));E=np.full((30,90),np.nan);n=0;bord=[]
    for j,(c,L) in enumerate(plan):
        mv=[mover(i) for i in c];h=(x+r.integers(N))%N<N//2;cut=h[LA]!=h[LB]
        for t in range(L):
            two=lambda u:mv[0](u) if len(c)==1 else np.where(h[:,None],mv[0](u),mv[1](u))
            v=R*two(v)+np.sqrt(1-R*R)*(CH@r.normal(0,1,(M,2)));pred,F=(R*two(m),None) if arm=='told' else run(m,W);E[j,t]=np.sqrt(np.mean((pred-v)**2))
            at=r.permutation(M)[:T];z=v[at]+r.normal(0,NOISE,(T,2));s=z-pred[at];P=np.clip(.9*P+.1*(np.mean(s*s)-NOISE**2),.05,1.)
            m=pred+P*C[:,at]@np.linalg.solve(P*C[np.ix_(at,at)]+NOISE**2*np.eye(T),s)
            if arm=='told':continue
            f=F[at];want=s+np.einsum('mf,mfo->mo',f,W[at]);FF*=lam;FT*=lam;FF[at]+=f[:,:,None]*f[:,None,:]/(NOISE**2+P);FT[at]+=f[:,:,None]*want[:,None,:]/(NOISE**2+P)
            FF=(B_@FF.reshape(M,-1)).reshape(FF.shape);FT=(B_@FT.reshape(M,-1)).reshape(FT.shape)
            if t%3==0:
                Pi=np.linalg.inv(Qs+1e-4*np.eye(20));b=(FT*size).reshape(M,20)+Pi@W0;n_=1 if ev>=99 else M
                H=np.zeros((n_,20,20));H[:,0::2,0::2]=FF[:n_]*size;H[:,1::2,1::2]=FF[:n_]*size;V=np.linalg.inv(H+Pi);w=np.broadcast_to(np.einsum('mij,mj->mi',V,b[:n_]),(M,20));W=w.reshape(M,10,2)
                n+=1;e=max(1/n,1/600);d=w-W0;W0=W0+e*d.mean(0);Qs=Qs+e*(d.T@d/M+V.mean(0)-Qs)
                if ev<99:
                    df=w[LA]-w[LB];dd=np.einsum('li,ij,lj->l',df,Pi,df);cc=1/(1+(dd/(1e-9+np.median(dd)))**2)
                    if arm=='agree':B_=np.linalg.matrix_power(spread(cc),ev)
                    if len(c)==2 and t>60 and j>=24:bord.append((cc[cut].mean(),cc[~cut].mean()))
    return arm,lam,ev,E,np.array(bord).mean(0) if bord else np.zeros(2)
if __name__=='__main__':
    t=time.time();J_=[('lines',.95,99),('lines',.95,1),('agree',.95,2),('agree',.95,4),('told',0,0)]
    with Pool(4) as p:res=p.map(life,[(w,a,16,l,ev) for a,l,ev in J_ for w in range(4)],chunksize=1)
    B=[(0,8),(8,15),(15,30),(30,60),(60,90)];print('16 touches. Two halves that change differently. Moments since the switch',B)
    for a,l,ev in J_:
        q=[(E,b) for c,d,f,E,b in res if c==a and d==l and f==ev];e=np.nanmean([i[0] for i in q],0);print('  ',a.ljust(8),f'memory {l} evening {ev}'.ljust(24),*[f'{np.nanmean(e[24:,i:j]):.2f}' for i,j in B],'  how readily laws pass between neighbours: across the true border, elsewhere',np.round(np.mean([i[1] for i in q],0),2))
    print(round(time.time()-t),'s')
