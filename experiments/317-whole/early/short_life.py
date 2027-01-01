"""python whole.py out.csv first last [dt] [arms]. One medium, one life, everything found so far at work together.

Before birth  waves let neighbours agree on left and right (E316)
Season 1      A: one journey, always in the same place. D: another, unrelated. Two starts that only bring noise
Season 2      B replaces A. It begins as A did and then goes another way
Season 3      C1 and C2: A's shape, moved and turned, in places never used. D has gone
Season 4      A returns, beside C1
At each moment the sites weigh what is on offer, and staying quiet, for one pool of attention (E313). A quiet moment is
spent in replay (E314). Room is limited (E306, E312).
"""
import sys,time,pandas as pd,numpy as np
from multiprocessing import Pool
from language import *
L=8;SEASON=30;SEASONS=(('A','D'),('B','D'),('C1','C2'),('A','C1'));NOISE=2
SMOOTH=.5;HOPE=.3;PULL=.01;FLOOR=.1;GAMMA=.9;SHARP=100.;SELF=30.;JIT=.3
FULL=dict(k=1.,dreams=True,choice=True,language='learned',rho=.5,room=16.,A=True,wait=.15,vivid=0.,pick=False,noise=2,krho=.5)
ARMS={'whole':{},'given_language':dict(language='given'),'no_language':dict(language='private'),'no_patterns':dict(k=0.),'no_dreams':dict(dreams=False),
      'no_choice':dict(choice=False),'no_release':dict(rho=0.),'free_room':dict(room=np.inf),'vivid':dict(vivid=1.),'pick':dict(pick=True),'vivid_pick':dict(vivid=1.,pick=True),'vivid_pick_w08':dict(vivid=1.,pick=True,wait=.08),'vivid_pick_r24':dict(vivid=1.,pick=True,room=24.),'vivid_r24':dict(vivid=1.,room=24.),'vivid_pick_free':dict(vivid=1.,pick=True,room=np.inf),'d_lang':dict(vivid=1.,pick=True,room=24.,language='given'),'d_quietworld':dict(vivid=1.,pick=True,room=24.,noise=0),'d_both':dict(vivid=1.,pick=True,room=24.,noise=0,language='given'),'k2':dict(vivid=1.,pick=True,room=24.,krho=.2),'k1':dict(vivid=1.,pick=True,room=24.,krho=.1),'k05':dict(vivid=1.,pick=True,room=24.,krho=.05),'k0':dict(vivid=1.,pick=True,room=24.,krho=0.),'k1_lang':dict(vivid=1.,pick=True,room=24.,krho=.1,language='given'),'k1_r16':dict(vivid=1.,pick=True,krho=.1),'d_turns':dict(vivid=1.,pick=True,room=24.,choice=False),'d_turns_both':dict(vivid=1.,pick=True,room=24.,choice=False,noise=0,language='given'),'never_met_A':dict(A=False),
      'nothing':dict(k=0.,dreams=False,choice=False,language='private')}
def walk(rng,p,ban):
    p=list(p)
    while len(p)<L:
        o=[int(j) for j in NB[:,p[-1]] if int(j) not in p and int(j) not in ban and sum(int(k) in p for k in NB[:,j])==1]
        if not o:return None
        p.append(int(rng.choice(o)))
    return np.array(p)
def sure(rng,p,ban):
    while True:
        q=walk(rng,p,ban)
        if q is not None:return q
def world(seed):
    rng=np.random.default_rng([seed,61])
    while True:
        A=route(rng,L);B=next((q for q in (walk(rng,A[:4],set(A[4:].tolist())) for _ in range(200)) if q is not None and q[4]!=A[4]),None)
        if B is None:continue
        ban=set(A.tolist()+B.tolist());T=dict(A=A,B=B)
        for name,src in(('C1',A),('C2',A),('D',None),('S',None),('A_other',None)):
            q=moved(rng,route(rng,L) if src is None else src,ban)
            if q is None:break
            T[name]=q;ban|=set(q.tolist())
        if len(T)<7:continue
        st=[];free=[x for x in range(NN) if x not in ban]
        for x in rng.permutation(free):
            if sum(walk(rng,[int(x)],ban) is not None for _ in range(20))>=10:st.append(int(x))
            if len(st)==2*len(SEASONS):return T,st,ban
def compete(v,rng):
    u=np.full(len(v),1/len(v))
    for _ in range(100):f=SHARP*v+SELF*u+JIT*10*rng.normal(size=len(v));u=u*np.exp(.01*(f-(u*f).sum()));u/=u.sum()
    return u
class Records:
    def __init__(s):s.err=np.full(NN,np.nan);s.prog=np.full(NN,HOPE);s.away=np.zeros(NN)
    def pull(s,x):
        e=s.err[x];grasp=np.where(np.isnan(e),1.,np.clip((.75-e)/.75,FLOOR,1));return np.abs(s.prog[x])+PULL*s.away[x]*grasp
    def hear(s,path,sur):
        s.away+=1;s.away[path]=0;x=w=0.
        for k in range(len(path)-1,0,-1):
            if np.isnan(sur[k]):x=w=0.;continue
            x=sur[k]+GAMMA*x;w=1+GAMMA*w;i=path[k-1];new=x/w
            step=s.prog[i] if np.isnan(s.err[i]) else s.err[i]-new;s.prog[i]+=SMOOTH*(step-s.prog[i]);s.err[i]=new
def tongue(seed,kind):
    if kind=='given':return TURN
    return (grow(seed,NB,300) if kind=='learned' else Tongue(np.random.default_rng([seed,51]))).turns()
def live(seed,arm,dt):
    o={**FULL,**ARMS[arm]};T,st,ban=world(seed);turn=tongue(seed,o['language']);C,K=naive();R=Records()
    g=np.random.default_rng([seed,62]);walkers=np.random.default_rng([seed,63])
    prm=params(use_k=o['k'],eta=1.5,rate=.1,rho=o['rho'],krho=o['krho']);asleep=params(use_k=o['k'],eta=1.5,rate=.1,teach=.1,vivid=o['vivid'])
    exam=lambda n:(lambda a:(a[0]-a[1])/(L-1))(meet(C.copy(),K.copy(),T[n],prm,False,turn=turn,dt=dt));rows=[];count=dict(real=0,noise=0,quiet=0)
    for s,names in enumerate(SEASONS):
        names=['A_other' if n=='A' and s==0 and not o['A'] else n for n in names]
        rows+=[dict(season=s+1,moment=0,thing=n,score=exam(n)) for n in {'A','C1','C2','S',*names}]
        for m in range(SEASON):
            noise=[sure(walkers,[x],ban) for x in st[2*s:2*s+o['noise']]];things=[T[n] for n in names]+noise;x=np.array([p[0] for p in things])
            if o['choice']:
                u=compete(np.append(R.pull(x),o['wait']),g);k=int(u.argmax()) if u.max()>=.5 else len(x)
            else:k=int(g.choice(len(x)+1,p=[*[.6/len(x)]*len(x),.4]))
            if k<len(x):
                a=meet(C,K,things[k],prm,turn=turn,dt=dt);R.hear(things[k],a[2]);count['real' if k<len(names) else 'noise']+=1
            else:
                R.away+=1;count['quiet']+=1
                if o['dreams']:
                    b=starts(C)
                    if o['pick'] and len(b):                       # dream of what is understood, in proportion
                        q=np.clip((.75-np.nan_to_num(R.err[b],nan=1.))/.75,0,1);b=b[q>0];q=q[q>0]
                    else:q=np.ones(len(b))
                    if len(b):dream(C,K,int(g.choice(b,p=q/q.sum())),asleep,turn=turn,dt=dt)
            squeeze(C,K,o['room'])
            if (m+1)%5==0:rows+=[dict(season=s+1,moment=m+1,thing=n,score=exam(n)) for n in names]
    d=pd.DataFrame(rows);d['seed']=seed;d['arm']=arm
    for c in count:d[c]=count[c]/(SEASON*len(SEASONS))
    return d
def f(a):return live(*a)
if __name__=='__main__':
    t=time.time();dt=float(sys.argv[4]) if len(sys.argv)>4 else .1;A=sys.argv[5].split(',') if len(sys.argv)>5 else list(ARMS)
    with Pool(int(sys.argv[6]) if len(sys.argv)>6 else 4) as p:d=pd.concat(p.map(f,[(s,a,dt) for s in range(int(sys.argv[2]),int(sys.argv[3])+1) for a in A],chunksize=2))
    d.to_csv(sys.argv[1],index=False);print('seconds',round(time.time()-t))
