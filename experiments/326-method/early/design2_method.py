"""E326. A, a conflicting B, then C: A's way of being arranged in places A never had. Then A again. The sheet of E324 (links.py is a copy).

A layout is a set of lasting walls. Its style is how regions are drawn out: along the sheet (A, C), across it (B), or neither (O).
Links learn a layout, and a layout belongs to its places. One layer deeper sits a law: how a link should be judged from its own
evidence and from that of the links around it, quick and slow. Every place holds its own copy and copies even out between neighbours.
  links   no law. Each link trusts its own slow evidence (E324)
  law     one law, always learning
  laws    three laws side by side. Each place listens to the one that has lately predicted best nearby, and mostly that one learns
"""
from links import *
STRETCH=dict(A=4.,C=4.,B=1/4,O=1.)
def layout(seed,name,number=0,regions=8):
    r=np.random.default_rng([seed,'ABCO'.index(name),number,326]);s=STRETCH[name]**.5;
    c=r.uniform(0,N,(regions,2));d=[(s*np.minimum(abs(_y-a),N-abs(_y-a)))**2+(np.minimum(abs(_x-b),N-abs(_x-b))/s)**2 for a,b in c];return np.argmin(d,0)
_y,_x=np.divmod(np.arange(M),N);_at=lambda y,x:(y%N)*N+x%N
# links around a link. 0: beside it, same direction (a wall running on). 1: before and after it in line. 2: the four crossing ones that touch it
H,V=np.arange(M),M+np.arange(M)
AROUND=[np.stack([np.r_[_at(_y-1,_x),M+_at(_y,_x-1)],np.r_[_at(_y+1,_x),M+_at(_y,_x+1)]]),
        np.stack([np.r_[_at(_y,_x-1),M+_at(_y-1,_x)],np.r_[_at(_y,_x+1),M+_at(_y+1,_x)]]),
        np.stack([np.r_[V,H],np.r_[M+_at(_y,_x+1),_at(_y+1,_x)],np.r_[M+_at(_y-1,_x),_at(_y,_x-1)],np.r_[M+_at(_y-1,_x+1),_at(_y+1,_x-1)]])]
NF=9;SIDE=np.stack([_at(_y-1,_x),_at(_y+1,_x),_at(_y,_x-1),_at(_y,_x+1)])
def features(q,s):return np.stack([np.ones(LN),q,s]+[z[a].mean(0) for a in AROUND for z in(q,s)],1)
def even(t,k=6):
    """t: one value per place first. Copies even out with the four neighbours."""
    for _ in range(k):t=.2*t+.8*t[SIDE].mean(0)
    return t
def live(seed,history='ABCA',arm='laws',kinds=4,n=40,quick=.3,slow=.06,experts=3,sharp=200.,memory=.8,keep=1.,pull=20.):
    """kinds: how many layouts of its style a season holds, met one after another. keep: how much of the law's experience survives each problem."""
    nb=np.random.default_rng([seed,3261]);P=[np.zeros(LN),np.zeros(LN)];Q=[np.ones(LN),np.ones(LN)];lay={(c,j):layout(seed,c,j) for c in 'ABCO' for j in range(kinds)}
    E=experts if arm=='laws' else 1;keep=keep if arm!='law_recent' else .96;base=np.zeros(NF);base[2]=1.
    FF=np.zeros((M,2,E,NF,NF))+np.eye(NF)*pull/M;FT=FF@base;FT+=.3*nb.normal(size=(1,2,E,NF))*pull/M*(E>1);W=np.linalg.solve(FF,FT[...,None])[...,0];bad=np.zeros((M,E));out=[]
    for k in range(n*len(history)):
        name=history[k//n];R=lay[name,(k%n)*kinds//n];w=(R,np.ones(M),np.random.default_rng([seed,k,7]));y,at,z=problem(w);v=np.empty(M);v[at]=z
        f=features(*[np.clip(P[i]/np.maximum(Q[i],.05),-1,1) for i in(0,1)]);g=np.exp(-sharp*(bad-bad.min(1,keepdims=True)));g/=g.sum(1,keepdims=True)
        each=np.stack([np.einsum('mef,mf->me',W[:,o],f[o*M:(o+1)*M]) for o in(0,1)]);like=np.concatenate([(each[o]*g).sum(1) for o in(0,1)])
        if arm=='links':like=f[:,2]
        if arm=='quick':like=f[:,1]
        like=np.clip(like,-.97,.97);S=matrix(conduct(like),np.sign(like));e=np.sqrt(np.mean((settle(S,at[:32],z[:32])-y)**2));same=R[A]==R[B]
        out.append(dict(seed=seed,history=history,arm=arm,kinds=kinds,n=k+1,season=k//n+1,k=k%n+1,since=k%(n//kinds)+1,e=e,inside=like[same].mean(),wall=like[~same].mean(),**{f'g{i}':g[:,i].mean() for i in range(E)}))
        t=np.clip(v[A]*v[B],-3,3)                                                                  # what happened: did the two ends move together this time
        if arm not in('links','quick'):
            er=np.stack([t[o*M:(o+1)*M][:,None]-each[o] for o in(0,1)]);bad=even(memory*bad+(1-memory)*(er**2).mean(0),30)
            g=np.exp(-sharp*(bad-bad.min(1,keepdims=True)));g/=g.sum(1,keepdims=True)
            for o in(0,1):F=f[o*M:(o+1)*M];FF[:,o]=keep*FF[:,o]+g[:,:,None,None]*(F[:,None,:,None]*F[:,None,None,:]);FT[:,o]=keep*FT[:,o]+g[:,:,None]*(F*t[o*M:(o+1)*M][:,None])[:,None,:]
            FF,FT=even(FF),even(FT);W=np.linalg.solve(FF,FT[...,None])[...,0]
        for i,q in enumerate((quick,slow)):P[i]+=q*(v[A]*v[B]-P[i]);Q[i]+=q*((v[A]**2+v[B]**2)/2-NOISE**2-Q[i])
    return out,W,lay
