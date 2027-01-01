# A quick check made before the plan for E329. Small, and not evidence. A pattern that moves and changes by a rule, felt through a few noisy touches per moment.
import numpy as np,time
from multiprocessing import Pool
N=16;M=256;NOISE=.4;y,x=np.divmod(np.arange(M),N);R=.97
k=np.minimum(np.arange(N),N-np.arange(N));g=np.exp(-k**2/2/1.8**2);g1=np.fft.ifft(np.maximum(np.fft.fft(g).real,1e-4)).real;g1/=g1[0]
S=np.outer(g1,g1)[(y[:,None]-y[None])%N,(x[:,None]-x[None])%N]+1e-4*np.eye(M);CH=np.linalg.cholesky(S)
def rule(dx,dy,sg=1.):return sg,np.ravel((y-dy)%N*N+(x-dx)%N)             # place p next feels what q=p-d felt now, times sg
RULES={'stays':rule(0,0),'along':rule(1,0),'across':rule(0,1),'stays, flips':rule(0,0,-1.),'along, flips':rule(1,0,-1.),'along and across':rule(1,1)}
def f(a):
    w,true,T=a;r=np.random.default_rng([w,T]);sg,q=RULES[true];v=CH@r.normal(0,1,M);st={k:(np.zeros(M),S.copy()) for k in RULES};st['half along, half flips']=(np.zeros(M),S.copy());out={k:[] for k in st};out['only this moment']=[]
    for t in range(40):
        at=r.permutation(M)[:T];z=v[at]+r.normal(0,NOISE,T)
        for k,(m,P) in st.items():
            K=P[:,at]@np.linalg.inv(P[np.ix_(at,at)]+NOISE**2*np.eye(T));m=m+K@(z-m[at]);P=P-K@P[at]
            if k in RULES:s2,q2=RULES[k];m2=R*s2*m[q2];P2=R*R*P[np.ix_(q2,q2)]+(1-R*R)*S
            else:
                F=np.zeros((M,M))
                for kk in('along','stays, flips'):s2,q2=RULES[kk];F[np.arange(M),q2]+=.5*s2
                m2=R*F@m;P2=R*R*F@P@F.T+(1-R*R)*S
            st[k]=(m2,P2)
        h=S[:,at]@np.linalg.solve(S[np.ix_(at,at)]+NOISE**2*np.eye(T),z)
        v=R*sg*v[q]+np.sqrt(1-R*R)*(CH@r.normal(0,1,M))
        if t>=20:
            for k,(m,P) in st.items():out[k].append(np.sqrt(np.mean((m-v)**2)))
            out['only this moment'].append(np.sqrt(np.mean((R*sg*h[q]-v)**2)))
    return true,T,{k:np.mean(o) for k,o in out.items()}
if __name__=='__main__':
    t=time.time()
    with Pool(4) as p:res=p.map(f,[(w,k,T) for k in RULES for T in(8,16) for w in range(8)],chunksize=2)
    ks=list(res[0][2])
    for T in(8,16):
        print(f'\n{T} touches of 256 each moment. Error on what every place will feel next (1 = knowing nothing). Rows: how the world moves. Columns: what the sheet believes');print(' '*18,*[k[:16].rjust(17) for k in ks])
        for tr in RULES:print(tr.ljust(18),*[f"{np.mean([d[k] for a,b,d in res if a==tr and b==T]):17.3f}" for k in ks])
    print(round(time.time()-t),'s')
