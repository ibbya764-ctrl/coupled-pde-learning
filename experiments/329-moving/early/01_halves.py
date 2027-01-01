# A quick check made before the plan for E329. Small, and not evidence. How much is knowing the right way of being arranged worth, and do pieces recombine?
import numpy as np,time
from multiprocessing import Pool
N=16;M=256;NOISE=.4;PRIV=.3;LEAK=.15;y,x=np.divmod(np.arange(M),N)
def tor(a,b):d=abs(a-b);return np.minimum(d,N-d)
def layout(r,Lh,Lv):
    k=max(2,int(round(M/(Lh*Lv))));c=r.uniform(0,N,(k,2));return np.argmin([(tor(x,b)/Lh)**2+(tor(y,a)/Lv)**2 for a,b in c],0)
kh=2-2*np.cos(2*np.pi*np.fft.fftfreq(N))
def cov(ch,cv):
    g=np.fft.ifft2(1/(LEAK+ch*kh[None,:]+cv*kh[:,None])).real;return g[(y[:,None]-y[None])%N,(x[:,None]-x[None])%N]
G=[.02,.05,.1,.2,.4,.8,1.6,3.2,6.4];PAIRS=[(a,b) for a in G for b in G];ST={'long,short (A)':(8,2),'short,long (B)':(2,8),'long,long (new)':(8,8),'short,short (new)':(2,2)}
def f(a):
    s,st,T,w=a;r=np.random.default_rng([w,list(ST).index(st),T]);R=layout(r,*ST[st]);o=np.zeros(len(PAIRS));told=0
    for _ in range(2):
        v=np.sqrt(1-PRIV**2)*r.normal(0,1,R.max()+1)[R]+PRIV*r.normal(0,1,M);at=r.permutation(M)[:T];z=v[at]+r.normal(0,NOISE,T)
        for i,C in enumerate(CC):o[i]+=np.sqrt(np.mean((C[:,at]@np.linalg.solve(C[np.ix_(at,at)]+NOISE**2*np.eye(T),z)-v)**2))/2
        K=(R[:,None]==R[None])*(1-PRIV**2)+PRIV**2*np.eye(M);told+=np.sqrt(np.mean((K[:,at]@np.linalg.solve(K[np.ix_(at,at)]+NOISE**2*np.eye(T),z)-v)**2))/2
    return st,T,o,told
t=time.time();CC=[cov(*p) for p in PAIRS]
with Pool(4) as p:res=p.map(f,[(0,s,T,w) for s in ST for T in(16,32) for w in range(60)],chunksize=8)
for T in(16,32):
    E={s:np.mean([o for a,b,o,_ in res if a==s and b==T],0) for s in ST};best={s:int(np.argmin(E[s])) for s in ST};avg=int(np.argmin(E['long,short (A)']+E['short,long (B)']))
    a,b=PAIRS[best['long,short (A)']],PAIRS[best['short,long (B)']]
    print(f'\n{T} touches of 256. Error on the first problem of a layout never seen (1 = knowing nothing)');print('world'.ljust(20),'right way  A way  B way  blend of A and B | pieces: along from one, across from the other | layout told')
    for s in ST:
        h=a[0] if s.startswith('long') else b[0];v=b[1] if s.split(' ')[0].endswith('long') else a[1];pc=PAIRS.index((h,v))
        print(s.ljust(20),*[f'{E[s][i]:8.3f}' for i in(best[s],best['long,short (A)'],best['short,long (B)'],avg)],'         |',f'{E[s][pc]:8.3f}',' '*30,'|',round(np.mean([q for a_,b_,_,q in res if a_==s and b_==T]),3),' best strengths',PAIRS[best[s]],'pieces',(h,v))
print(round(time.time()-t),'s')
