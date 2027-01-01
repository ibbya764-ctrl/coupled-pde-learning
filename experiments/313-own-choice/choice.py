"""python choice.py out.csv first last [dt]. The E312 life, with the choice made inside the sheet.

The sheet has no list of things. At the start of a moment the world touches nine sites faintly at once. Those sites compete
for one pool of attention. Whoever holds over half of it is attended, and the world goes on with that journey. If nobody
does, the moment is lost. Each site keeps only its own record: how surprising things turned out after it last fired
(handed back from site to site along the way activity went), whether that has been changing, and how long it has been quiet.
"""
import sys,csv,time
from multiprocessing import Pool
import life
from life import *
GAMMA=.9;SHARP=100.;SELF=30.;JIT=.3;QUIET=.15;KAPPA=6.;COST=.5;RELAX=.05
# arm: who chooses, how far surprise is handed back
ARMS={'turns':('turns',0),'random':('random',0),'outside_rule':('rule',0),'weighs':('pool',GAMMA),'weighs_next_step':('pool',0.),
      'weighs_no_handback':('pool',None),'weighs_or_waits':('wait',GAMMA),'fixed_price_0.08':('price',GAMMA,.08),'fixed_price_0.20':('price',GAMMA,.2),'one_law':('law',GAMMA),'told':('told',0)}
class Own(life.World):
    """Adds to the E312 sheet: who set each site off, and how unexpected that was."""
    def begin(self):z=(len(self.C),N*N);self.frm=np.full(z,-1);self.sur=np.full(z,np.nan);self.hit=np.zeros(z,bool)
    def go(self,touch,hold,learn):
        b=np.nonzero(touch>=0)[0]
        if len(b) and learn:
            s=touch[b];rn=nb(self.r).reshape(len(self.C),4,-1)[b,:,s];d=rn.argmax(1);ok=rn.max(1)>.05;self.hit[b,s]=True
            self.frm[b[ok],s[ok]]=NB[d[ok],s[ok]];self.sur[b[ok],s[ok]]=1-self.flat[b[ok],d[ok],s[ok]]/S
        super().go(touch,hold,learn)
    def handed_back(self,g):
        """Each site averages the surprise of those it set off with what they pass back, fading by g per step."""
        B=len(self.C);X=np.zeros((B,N*N));W=X.copy();b,j=np.nonzero(self.frm>=0);s=self.frm[b,j];g=g[b]
        for _ in range(L):
            x=np.zeros_like(X);w=np.zeros_like(W);np.add.at(x,(b,s),self.sur[b,j]+g*X[b,j]);np.add.at(w,(b,s),1+g*W[b,j]);X,W=x,w
        return np.where(W>0,X/np.maximum(W,1e-9),np.nan)
def compete(v,rng):
    """Shares of one pool. A share grows when its pull beats the pool's average. Same form as the habit law."""
    u=np.full(len(v),1/len(v))
    for _ in range(100):
        f=SHARP*v+SELF*u+JIT*10*rng.normal(size=len(v));u=u*np.exp(.01*(f-(u*f).sum()));u/=u.sum()
    return u
def job(a):
    seeds,dt=a;rows=[];names=[(x,r) for r in ROOMS for x in ARMS];n=len(seeds);B=n*len(names);arm=[x for x in names for _ in seeds];sd=[seeds[b%n] for b in range(B)];b=np.arange(B)
    how=np.array([ARMS[x][0] for x,_ in arm]);gam=np.array([ARMS[x][1] or 0. for x,_ in arm]);deaf=np.array([ARMS[x][1] is None for x,_ in arm])
    paths=np.tile(np.stack([world(s) for s in seeds]),(len(names),1,1,1));C=naive(B);f=C.reshape(B,4,-1)
    for i in range(3,6):
        p=paths[:,0,i];d=link(p)
        for k in range(L-1):f[b,:,p[:,k+1]]=.01*S;f[b,d[:,k],p[:,k+1]]=.97*S
    w=Own(C,dt,np.ones(B,bool),np.array([ROOMS[r] for _,r in arm]));pick=[np.random.default_rng([s,14]) for s in sd];order=np.stack([x.permutation(NT) for x in pick])
    z=(B,N*N);err=np.full(z,np.nan);prog=np.full(z,HOPE);away=np.zeros(z);ready=np.zeros(z)                  # kept by sites
    E=np.full((B,NT),np.nan);G=np.full((B,NT),HOPE);A=np.zeros((B,NT))                                      # kept by the outside rule
    for m in range(LIFE):
        now=np.zeros(B,int);lost=np.zeros(B,bool);start=paths[:,m,:,0];top=np.full(B,np.nan)
        for i in range(B):
            k=how[i];tie=1e-6*pick[i].random(NT);s=start[i]
            if k=='turns':now[i]=order[i,m%NT];continue
            if k=='random':now[i]=pick[i].integers(NT);continue
            if k in('rule','told'):
                e=E[i];grasp=np.where(np.isnan(e),1.,np.clip((.75-e)/.75,FLOOR,1))
                now[i]=np.argmax(np.abs(G[i])+PULL*A[i]*grasp+tie) if k=='rule' else np.argmax((np.where(np.isnan(e),1.,e)+.02*A[i]+tie)[:6]);continue
            e=err[i,s];grasp=np.where(np.isnan(e),1.,np.clip((.75-e)/.75,FLOOR,1));v=np.abs(prog[i,s])+PULL*away[i,s]*grasp
            if k=='price':
                c=np.nonzero(v>ARMS[arm[i][0]][2])[0];lost[i]=not len(c);now[i]=pick[i].choice(c) if len(c) else 0
            elif k=='wait':                                     # staying quiet competes for the pool as well, with a fixed pull
                u=compete(np.append(v,QUIET),pick[i]);j=u.argmax();top[i]=u.max();lost[i]=j==NT or u.max()<.5;now[i]=0 if j==NT else j
            else:
                u=compete(ready[i,s]/SHARP*10 if k=='law' else v,pick[i]);now[i]=u.argmax();top[i]=u.max();lost[i]=u.max()<.5
        P=paths[b,m,now];d=link(P);new=1-np.mean([w.C.reshape(B,4,-1)[b,d[:,k],P[:,k+1]]/S for k in range(L-1)],0)
        w.begin();P2=P.copy();t=w.moment(np.where(lost[:,None],-1,P2))
        x=w.handed_back(gam);x[deaf]=np.nan;hit=w.hit;away+=1;away[hit]=0
        # sites that heard back compare it with last time. Sites that fired and heard nothing keep what they had.
        got=hit&~np.isnan(x);step=np.where(np.isnan(err),prog,err-x);prog=np.where(got,prog+SMOOTH*(step-prog),prog)
        gain=np.where(np.isnan(err),HOPE,np.abs(err-x));err=np.where(got,x,err);ready*=1-RELAX;ready=np.where(hit,ready+KAPPA*np.where(got,gain,0)-COST,ready)
        if deaf.any():err[deaf]=np.where(hit[deaf],.75,err[deaf]);prog[deaf]=np.where(hit[deaf],0.,prog[deaf])
        g=~lost;i=b[g];step=np.where(np.isnan(E[b,now]),G[b,now],E[b,now]-new);G[i,now[i]]+=SMOOTH*(step[i]-G[i,now[i]]);E[i,now[i]]=new[i];A+=1;A[i,now[i]]=0
        for i in b:rows.append([*arm[i],sd[i],m,'lost' if lost[i] else KIND[now[i]],-1 if lost[i] else now[i],*t[i].astype(int),round(float(new[i]),3),'',''])
        if m+1 in CHECK:
            q=exam(w.C,paths[:,m],dt);r=w.held().sum(1)
            for i in b:
                for j in range(6):rows.append([*arm[i],sd[i],m+1,'exam_'+KIND[j],j,*q[i,j].astype(int),'',round(float(r[i]),2),int(j in(2,5))])
    return rows
if __name__=='__main__':
    out,a,z=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);dt=float(sys.argv[4]) if len(sys.argv)>4 else .1
    s=list(range(a,z+1));t=time.time();k=max(1,-(-len(s)//4))
    with Pool(4) as p:rows=sum(p.map(job,[(s[i:i+k],dt) for i in range(0,len(s),k)],chunksize=1),[])
    with open(out,'w') as f:w=csv.writer(f);w.writerow('arm room seed moment kind thing prepared false error held changes'.split());w.writerows(rows)
    print('seconds',round(time.time()-t))
