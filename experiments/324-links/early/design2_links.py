"""E324. The lesson lives in short links, and the sheet keeps it alive by stirring itself.

256 places on a 16 x 16 torus, each joined only to its four neighbours. What the sheet expects is a field x that settles by
    dx/dt = sum over neighbours c (sign x_neighbour - x) - LEAK x + (touches here)(their mean - x)/noise
so expectation flows through links, and a touched place is held near what it felt. c is how easily a link passes things on.
c comes from a slow memory r in each link: how alike its two ends have been when both were touched in the same problem.
Quiet season: links fade towards how they were at birth. Random stirrings may run through the sheet, and links learn from those as they do from touches.
"""
import numpy as np
N=16;M=N*N;NOISE=.4;PRIVATE=.3;LEAK=.15;BIRTH=0.;EVEN=.5;CMAX=6.;_y,_x=np.divmod(np.arange(M),N)
A=np.r_[np.arange(M),np.arange(M)];B=np.r_[_y*N+(_x+1)%N,((_y+1)%N)*N+_x];LN=len(A)                          # the links
def world(seed,life,regions=8):
    """Walls that stay for life. Each problem gives every region a new level. In 'flipped', half the places feel it upside down."""
    r=np.random.default_rng([seed,324]);c=r.integers(0,N,(regions,2));d=[(np.minimum(abs(_y-a),N-abs(_y-a))**2+np.minimum(abs(_x-b),N-abs(_x-b))**2+r.uniform(0,.5)) for a,b in c];R=np.argmin(d,0)
    return R,(r.choice([-1.,1.],M) if life=='flipped' else np.ones(M)),r
def problem(w,T=M):
    R,sg,r=w;y=sg*(np.sqrt(1-PRIVATE**2)*r.normal(0,1,R.max()+1)[R]+PRIVATE*r.normal(0,1,M));at=r.permutation(M)[:T];return y,at,y[at]+r.normal(0,NOISE,T)
def conduct(r):a=np.clip(np.abs(r),0,.97);return np.minimum(a/(1-a*a),CMAX)
def matrix(c,s):
    L=np.zeros((M,M));np.add.at(L,(A,A),c);np.add.at(L,(B,B),c);np.add.at(L,(A,B),-c*s);np.add.at(L,(B,A),-c*s);L[np.diag_indices(M)]+=LEAK;return L
def settle(L,at,seen):
    H=L.copy();b=np.zeros(M);H[at,at]+=1/NOISE**2;b[at]=seen/NOISE**2;return np.linalg.solve(H,b)
def system(arm,r,w,mix):
    if arm=='alone':return np.eye(M)
    if arm=='told':
        R,sg,_=w;return np.linalg.inv(np.outer(sg,sg)*(R[:,None]==R[None])*(1-PRIVATE**2)+PRIVATE**2*np.eye(M))
    if arm=='unsigned':r=np.maximum(r,0)
    if arm=='rearranged':r=r[mix]
    return matrix(conduct(r),np.sign(r))
def learn(pq,xa,xb,rate,noise):
    """Each link keeps two slow averages: how its ends moved together, and how much they moved at all."""
    p,q=pq;return p+rate*(xa*xb-p),q+rate*((xa**2+xb**2)/2-noise**2-q)
def likeness(pq):return np.clip(pq[0]/np.maximum(pq[1],.05),-.97,.97)
AT=(8,16,32,64);ARMS=('alone','even','unsigned','links','rearranged','anywhere','told')
def score(S,w,n=10,cov=None):
    e=[]
    for _ in range(n):
        y,at,z=problem(w);e.append([np.sqrt(np.mean(((settle(S,at[:k],z[:k]) if cov is None else cov[:,at[:k]]@np.linalg.solve(cov[np.ix_(at[:k],at[:k])]+NOISE**2*np.eye(k),z[:k]))-y)**2)) for k in AT])
    return np.array(e)
def live(seed,life='walls',n=60,rate=.06,mu=.08):
    """Learning. Error on each new problem before its lesson is taken."""
    w=world(seed,life);pq=(np.full(LN,BIRTH),np.ones(LN));mix=np.random.default_rng([seed,9]).permutation(LN);G=np.eye(M);out=[]
    for k in range(n):
        y,at,z=problem(w);r=likeness(pq)
        for arm in ARMS:
            if arm=='anywhere':e=[np.sqrt(np.mean((G[:,at[:j]]@np.linalg.solve(G[np.ix_(at[:j],at[:j])]+NOISE**2*np.eye(j),z[:j])-y)**2)) for j in AT]
            else:S=system(arm,np.full(LN,EVEN) if arm=='even' else r,w,mix);e=[np.sqrt(np.mean((settle(S,at[:j],z[:j])-y)**2)) for j in AT]
            out.append(dict(seed=seed,life=life,arm=arm,n=k+1,**{f'e{j}':v for j,v in zip(AT,e)}))
        v=np.empty(M);v[at]=z;pq=learn(pq,v[A],v[B],rate,NOISE)
        K=G[:,at]@np.linalg.inv(G[np.ix_(at,at)]+NOISE**2*np.eye(len(at)));x=K@z;G=G+mu*(np.outer(x,x)+np.diag(np.diag(G-K@G[at]))-G)
    return out,pq,w
def quiet(pq,kind,steps,seed,fade=.03,rate=.06):
    """kind: none (links only fade), stir (stirrings travel through the links), still (each place stirs by itself), kept (no fading)."""
    g=np.random.default_rng([seed,77])
    for _ in range(steps):
        if kind!='kept':pq=(pq[0]+fade*(BIRTH-pq[0]),pq[1]+fade*(1-pq[1]))
        if kind in('stir','still'):
            u=g.normal(0,1,M)
            if kind=='stir':r=likeness(pq);u=np.linalg.solve(matrix(conduct(r),np.sign(r)),u)
            u=u/np.sqrt(np.mean(u*u));pq=learn(pq,u[A],u[B],rate,0)
    return pq
