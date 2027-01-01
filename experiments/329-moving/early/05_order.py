# A quick check made before the plan for E329. Small, and not evidence. Each place feels an arrow (wind). Rules: the pattern drifts, arrows turn, arrows mirror. Order matters for turn and mirror.
import numpy as np,time
from multiprocessing import Pool
N=16;M=256;NOISE=.4;y,x=np.divmod(np.arange(M),N);R=.97
k=np.minimum(np.arange(N),N-np.arange(N));g=np.exp(-k**2/2/1.8**2);g1=np.fft.ifft(np.maximum(np.fft.fft(g).real,1e-4)).real;g1/=g1[0]
S=np.outer(g1,g1)[(y[:,None]-y[None])%N,(x[:,None]-x[None])%N]+1e-4*np.eye(M);CH=np.linalg.cholesky(S)
DIR=[(0,0),(1,0),(-1,0),(0,1),(0,-1),(1,1),(-1,-1),(1,-1),(-1,1)];NB=np.stack([np.ravel((y-dy)%N*N+(x-dx)%N) for dx,dy in DIR])
I=np.eye(2);TURN=np.array([[0,1.],[-1,0]]);MIR=np.array([[-1.,0],[0,1]])
RULE={'along':(1,0,I),'across':(0,1,I),'turn':(0,0,TURN),'mirror':(0,0,MIR)}
def compose(names):
    dx=dy=0;A=I
    for n in names:dx+=RULE[n][0];dy+=RULE[n][1];A=A@RULE[n][2]                     # row vectors: first listed acts first
    return np.ravel((y-dy)%N*N+(x-dx)%N),A
kh=2-2*np.cos(2*np.pi*np.fft.fftfreq(N));C=np.fft.ifft2(1/(.15+1.*kh[None,:]+1.*kh[:,None])).real;C=C/C[0,0];C=C[(y[:,None]-y[None])%N,(x[:,None]-x[None])%N]
ft=lambda m:m[NB].transpose(1,0,2).reshape(M,18)
def f(a):
    w,pair,T,arm=a;r=np.random.default_rng([w,T]);fresh=lambda:CH@r.normal(0,1,(M,2));v=fresh();m=np.zeros((M,2));L=[];E=[];P=1.;who=[]
    for season,names in enumerate(((pair[0],),(pair[1],),pair)):
        q,A=compose(names);FF=np.eye(18)*20.;FT=np.zeros((18,2));K=np.zeros((18,2));bad={};n=240 if season<2 else 100
        for t in range(n):
            at=r.permutation(M)[:T];z=v[at]+r.normal(0,NOISE,(T,2));F=ft(m);c={'new':F@K}
            if season==2 and arm!='afresh':
                if arm=='told':c={'told':R*m[q]@A}
                else:
                    c['none']=R*m;c[0]=F@L[0];c[1]=F@L[1]
                    if arm in('together','first then second only'):c['12']=ft(c[0])@L[1]
                    if arm in('together','second then first only'):c['21']=ft(c[1])@L[0]
            for i,p in c.items():bad[i]=.85*bad.get(i,1.)+.15*np.mean((z-p[at])**2)
            use=min(c,key=lambda i:bad[i]) if season==2 else 'new';pred=c[use];s=z-pred[at]
            if season==2:E.append(np.sqrt(np.mean((pred-v)**2)));who.append(use)
            P=np.clip(.9*P+.1*(np.mean(s*s)-NOISE**2),.05,1.);G=P*C[:,at]@np.linalg.inv(P*C[np.ix_(at,at)]+NOISE**2*np.eye(T));FF=FF*.995+F[at].T@F[at];FT=FT*.995+F[at].T@z;K=np.linalg.solve(FF,FT);m=pred+G@s;v=R*v[q]@A+np.sqrt(1-R*R)*fresh()
        L.append(K.copy())
    return pair,T,arm,np.array(E),np.mean([u=='12' for u in who[5:50]])
if __name__=='__main__':
    t=time.time();prs=[('along','across'),('along','turn'),('turn','mirror'),('mirror','turn')];arms=('afresh','one at a time','second then first only','together','told')
    with Pool(4) as p:res=p.map(f,[(w,q,T,a) for q in prs for T in(8,16) for a in arms for w in range(12)],chunksize=4)
    B=[(0,3),(3,6),(6,12),(12,25),(25,50),(50,100)]
    for T in(8,16):
        print(f'\n{T} touches a moment. Error on the next moment in the NEW world (first rule, then second, every moment). Moments',B)
        for q in prs:
            for a in arms:
                e=np.mean([e for b,c,d,e,_ in res if b==q and c==T and d==a],0);print('  ',' then '.join(q).ljust(18),a.ljust(23),*[f'{e[i:j].mean():6.2f}' for i,j in B],('  right order awake '+f"{np.mean([u for b,c,d,_,u in res if b==q and c==T and d==a]):.0%}") if a=='together' else '')
    print(round(time.time()-t),'s')
