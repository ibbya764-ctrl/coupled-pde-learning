# A quick check made before the plan for E329. Small, and not evidence. (1) Eyes shut: after 8 moments nothing more comes in. How well does it run a change it never met?
# (2) If only few of its own parts may be awake at once, do the parts become the hidden kinds? By number of worlds lived through.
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
def world(r,c,n,T,W0,Q0,told=False,shut=10**9,still=False):
    v=CH@r.normal(0,1,(M,2));m=np.zeros((M,2));P=1.;E=[];w=W0.copy();Q=Q0.copy()
    for t in range(n):
        at=r.permutation(M)[:T];z=v[at]+r.normal(0,NOISE,(T,2))
        if still:pred,F=R*m,feat(m)
        elif told:pred=move(m,*c)*R
        else:pred,F=run(m,w.reshape(10,2))
        E.append(np.sqrt(np.mean((pred-v)**2)))
        if t>=shut:m=pred;v=R*move(v,*c);continue
        s=z-pred[at];P=np.clip(.9*P+.1*(np.mean(s*s)-NOISE**2),.05,1.)
        m=pred+P*C[:,at]@np.linalg.solve(P*C[np.ix_(at,at)]+NOISE**2*np.eye(T),s)
        if not told and not still:
            f=F[at];D=np.zeros((2*T,20));D[:T,0::2]=f;D[T:,1::2]=f;G=Q@D.T@np.linalg.inv(D@Q@D.T+(NOISE**2+P)*np.eye(2*T));w=w+G@s.T.ravel();Q=Q-G@D@Q+1e-6*np.eye(20)
        v=R*move(v,*c)+(np.sqrt(1-R*R)*(CH@r.normal(0,1,(M,2))) if t+1<shut else 0)
    return np.array(E),w
U=.6
def mixture(r):c=np.zeros(3);on=r.permutation(3)[:r.integers(1,3)];c[on]=r.choice([-1,1],len(on))*r.uniform(.3,1,len(on))*U;return c
def life(a):
    w,T,n=a;r=np.random.default_rng([w,T,5]);ends=[];cs=[];out={};born=(np.zeros(20),np.eye(20)*.05)
    for j in range(n):c=mixture(r);cs.append(c);ends.append(world(r,c,60,T,*born)[1])
    W=np.array(ends)
    for nw in(40,n):
        W0=W[:nw].mean(0);Z=W[:nw]-W0;Q0=Z.T@Z/nw+1e-4*np.eye(20)
        for i in range(12):
            q=np.random.default_rng([w,T,11,i]);c=q.choice([-1,1],3)*q.uniform(.3,.6,3);s=q.integers(1<<30)
            for arm,kw in(('fresh',dict(W0=born[0],Q0=born[1])),(f'after {nw} worlds',dict(W0=W0,Q0=Q0)),('believes nothing changes',dict(W0=W0,Q0=Q0,still=True)),('told',dict(W0=W0,Q0=Q0,told=True))):
                out.setdefault(arm,[]).append(world(np.random.default_rng(s),c,24,T,shut=12,**kw)[0])
    return T,{a:np.mean(o,0) for a,o in out.items()},W,np.array(cs)
def few(W,K=3,tries=300):
    """turn its own three lines so that as little as possible is awake on average (sum of sizes). Knows nothing of the hidden kinds"""
    Z=W-W.mean(0);u,s,vt=np.linalg.svd(Z,full_matrices=False);X=u[:,:K]*np.sqrt(len(W));r=np.random.default_rng(0);best=None
    for _ in range(40):
        B=np.linalg.qr(r.normal(0,1,(K,K)))[0]
        for it in range(200):
            a,_,b=np.linalg.svd(X.T@np.sign(X@B)*-1);B2=a@b*-1                    # orthogonal step that raises sparseness is the one that lowers sum|XB|
            # lowering sum|XB| over rotations: pairwise turns
            break
        for sweep in range(12):
            for i in range(K):
                for j in range(i):
                    Y=X@B;th=np.linspace(-np.pi/4,np.pi/4,41);q=[np.abs(Y[:,i]*np.cos(h)-Y[:,j]*np.sin(h)).sum()+np.abs(Y[:,i]*np.sin(h)+Y[:,j]*np.cos(h)).sum() for h in th];h=th[int(np.argmin(q))]
                    G=np.eye(K);G[i,i]=G[j,j]=np.cos(h);G[j,i]=-np.sin(h);G[i,j]=np.sin(h);B=B@G
        c=np.abs(X@B).sum()
        if best is None or c<best[0]:best=(c,B.copy())
    return X@best[1]
if __name__=='__main__':
    t=time.time();n=160
    with Pool(4) as p:res=p.map(life,[(w,16,n) for w in range(8)],chunksize=1)
    print('All three kinds together, never met. Error at each moment. Eyes open for moments 1-12, then shut')
    for arm in res[0][1]:print('  ',arm.ljust(26),*[f'{v:.2f}' for v in np.mean([o[arm] for _,o,_,_ in res],0)])
    print('\nMatch of its own parts to the hidden kinds, if few may be awake at once (1 = the same). Chance level from shuffled worlds')
    for nw in(20,40,80,160):
        a=[];b=[]
        for _,_,W,c in res:
            Y=few(W[:nw]);cc=np.abs(np.corrcoef(Y.T,c[:nw].T)[:3,3:]);import itertools
            a.append(max(np.mean([cc[i,p[i]] for i in range(3)]) for p in itertools.permutations(range(3))))
            r=np.random.default_rng(1);Qm=np.linalg.qr(r.normal(0,1,(3,3)))[0];cc=np.abs(np.corrcoef((Y@Qm).T,c[:nw].T)[:3,3:]);b.append(max(np.mean([cc[i,p[i]] for i in range(3)]) for p in itertools.permutations(range(3))))
        print('  ',nw,'worlds',np.round(a,2),' mean',round(np.mean(a),2),'  any other turn of the same three lines',round(np.mean(b),2))
    print(round(time.time()-t),'s')
