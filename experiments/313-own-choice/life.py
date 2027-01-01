"""python life.py out.csv first last [dt]. One life, nine things going on, one attended at a time.

Things: 3 NEW (learnable), 3 OLD (known at birth), 3 NOISE (a fresh random journey every time, never learnable).
Halfway through, one NEW and one OLD thing change for good. Each moment is one journey of 8 touches, or a rest.
"""
import sys,csv,time
from multiprocessing import Pool
from medium import *
L=8;HOP=15.;GAP=110.;WAIT=100.;ETA=1.;RHO=.5;LIFE=72;CHECK=(12,24,36,48,72);ROOM=32.;NT=9;KIND=['new']*3+['old']*3+['noise']*3
SMOOTH=.5;HOPE=.3;PULL=.01;FLOOR=.1           # memory of progress, hope for the untried, pull per moment away, pull of what never paid off
# What a moment on each thing is thought to be worth: recent progress there, plus a pull that grows while it is left
# alone. 'equal' pulls the same towards everything. 'worth' pulls in proportion to how well the thing came to be understood.
# The medium goes wherever that is highest, so staying always means being worth more than every alternative.
# arm: how it chooses, inner clock, knows its life is finite, every fourth moment is rest
ARMS={'turns':('turns',0,0,0),'random':('random',0,0,0),'stay_until_done':('stay',0,0,0),'biggest_surprise':('surprise',0,0,0),
      'equal_pull':('equal',0,0,0),'opportunity':('worth',0,0,0),'opportunity+clock':('worth',1,0,0),'opportunity+mortal':('worth',0,1,0),'opportunity+rest':('worth',0,0,1),'told':('told',0,0,0)}
ROOMS={'free':np.inf,'limited':ROOM}
def walk(rng,start,ban,n=L):
    """Non-self-touching journey of n sites from start, avoiding banned sites."""
    for _ in range(400):
        p=[start]
        while len(p)<n:
            o=[int(j) for j in NB[:,p[-1]] if int(j) not in p and int(j) not in ban and sum(int(k) in p for k in NB[:,j])==1]
            if not o:break
            p.append(int(rng.choice(o)))
        if len(p)==n:return p
def world(seed):
    """paths[moment][thing]. NEW and OLD things share no site with each other. Noise avoids them all."""
    rng=np.random.default_rng([seed,12])
    while True:
        ban=set();P=[];ok=True
        for i in range(6):
            free=[x for x in range(N*N) if x not in ban];p=walk(rng,int(rng.choice(free)),ban)
            if p is None:ok=False;break
            P.append(p);ban|=set(p)
        if not ok:continue
        later=list(P)
        for i in (2,5):
            q=walk(rng,P[i][0],ban)
            if q is None or q[1]==P[i][1]:ok=False;break
            later[i]=q;ban|=set(q)
        if not ok:continue
        free=[x for x in range(N*N) if x not in ban]
        st=[int(x) for x in rng.choice(free,3,replace=False)]
        if any(walk(rng,x,ban) is None for x in st):continue
        out=[[*(P if m<LIFE//2 else later),*(walk(rng,x,ban) for x in st)] for m in range(LIFE)]
        if all(p is not None for m in out for p in m):return np.array(out)
def link(p):
    """For each path, which neighbour the previous site is. p (...,L) -> (...,L-1)"""
    return (NB[:,p[...,1:]]==p[...,:-1]).argmax(0)
class World(Sheet):
    def __init__(self,C,dt,clock=None,room=None):
        super().__init__(C,dt=dt,habit=True);B=len(C);z=(B,N*N);self.clock=np.zeros(B,bool) if clock is None else clock;self.room=np.full(B,np.inf) if room is None else room
        self.pace=np.ones(z);self.fresh()
    def fresh(self):
        z=(len(self.C),N*N);self.wait=np.full(z,np.nan);self.seen=np.full(z,-1e9);self.elig=np.zeros((z[0],4,z[1]));self.tally=np.zeros((z[0],2))
    def strengthen(self,b,s,ev):
        h=self.flat[b,:,s]*np.exp(ETA*self.pace[b,s][:,None]*ev);self.flat[b,:,s]=h*S/h.sum(1,keepdims=True)
    def go(self,touch,hold,learn):
        rn=nb(self.r).reshape(len(self.C),4,-1);b=np.nonzero(touch>=0)[0];s=touch[b]
        if len(b):
            self.seen[b,s]=self.t;ok=~np.isnan(self.wait[b,s]);self.tally[b[ok],0]+=1
            if learn:
                # inner clock: surprise speeds a site's own time up, the expected slows it down
                c=self.clock[b];want=np.where(ok,.3,2.);self.pace[b,s]=np.where(c,self.pace[b,s]+.5*(want-self.pace[b,s]),1.)
                ev=np.where(ok[:,None],self.elig[b,:,s],rn[b,:,s]);self.strengthen(b,s,ev)
            self.wait[b[ok],s[ok]]=np.nan
        before=len(self.events);self.step(hold,learn=False,energy=False)
        if len(self.events)>before:
            e=self.events[-1];b=e[:,1].astype(int);s=e[:,2].astype(int);own=self.t-self.seen[b,s]>12;b,s=b[own],s[own]
            ev=rn[b,:,s];c=self.flat[b,:,s]*ev;k=(c.sum(1)>0)&np.isnan(self.wait[b,s]);b,s,ev,c=b[k],s[k],ev[k],c[k]
            self.wait[b,s]=self.t;self.elig[b,:,s]=c/c.sum(1,keepdims=True)*ev.max(1,keepdims=True)
        late=self.t-self.wait>WAIT
        if late.any():
            b,s=np.nonzero(late);self.tally[b,1]+=1;self.wait[b,s]=np.nan
            if learn:
                g=self.elig[b,:,s];w=g/np.maximum(g.sum(1,keepdims=True),1e-9);self.flat[b,:,s]+=(RHO*(w*w).sum(1))[:,None]*(S/4-self.flat[b,:,s])
    def moment(self,P,rest=None,rngs=None,learn=True):
        """Live one journey per world. Worlds marked rest get no touch and are left to their own jitter and energy."""
        B=len(P);rest=np.zeros(B,bool) if rest is None else rest;no=np.full(B,-1);self.flat=self.C.reshape(B,4,-1);self.fresh()
        for j in range(L):
            t=np.where(rest,-1,P[:,j]);hold=np.zeros((B,N*N));i=np.nonzero(t>=0)[0];hold[i,t[i]]=1;hold=hold.reshape(B,N,N)
            for q in range(round(HOP/self.dt)):self.go(t if q==0 else no,hold if q<round(1/self.dt) else None,learn)
        for q in range(round(GAP/self.dt)):self.go(no,None,learn)
        if rest.any():
            i=np.nonzero(rest)[0];g=[rngs[k] for k in i];q=Sheet(self.C[i],np.stack([x.uniform(0,1,(N,N)) for x in g]),self.dt,habit=True)
            for _ in range(round((L*HOP+GAP)/self.dt)):q.step(learn=True,noise=.03*self.dt**.5*np.stack([x.normal(size=(N,N)) for x in g]))
            self.C[i]=q.C
        if learn:self.squeeze()
        return self.tally.copy()
    def held(self):return (self.C.reshape(len(self.C),4,-1).max(1)/S-.25)/.75
    def squeeze(self):
        """Limited room: habits over the whole sheet share a budget. When it is exceeded all give way in proportion to their own pace."""
        f=self.C.reshape(len(self.C),4,-1)
        for b in np.nonzero(self.held().sum(1)>self.room)[0]:
            lo,hi=0.,20.
            for _ in range(30):
                x=(lo+hi)/2;tot=(self.held()[b]*np.exp(-x*self.pace[b])).sum();lo,hi=(x,hi) if tot>self.room[b] else (lo,x)
            f[b]=S/4+(f[b]-S/4)*np.exp(-hi*self.pace[b])
def exam(C,P,dt):
    """Nothing is learned here. Each NEW and OLD thing is met once. Returns prepared-minus-false per thing, out of 7."""
    B=len(C);w=World(np.repeat(C,6,0),dt);t=w.moment(P[:,:6].reshape(B*6,L),learn=False);return t.reshape(B,6,2)
def job(a):
    seeds,dt=a;rows=[];names=[(x,r) for r in ROOMS for x in ARMS];n=len(seeds);B=n*len(names);arm=[x for x in names for _ in seeds];sd=[seeds[b%n] for b in range(B)]
    how=np.array([ARMS[x][0] for x,_ in arm]);clock,mortal,rests=(np.array([bool(ARMS[x][k]) for x,_ in arm]) for k in (1,2,3))
    paths=np.stack([world(s) for s in seeds]);paths=np.tile(paths,(len(names),1,1,1))          # world, moment, thing, site
    C=naive(B);f=C.reshape(B,4,-1)
    for i in range(3,6):
        p=paths[:,0,i];d=link(p);b=np.arange(B)[:,None]
        for k in range(L-1):f[b[:,0],:,p[:,k+1]]=.01*S;f[b[:,0],d[:,k],p[:,k+1]]=.97*S
    w=World(C,dt,clock,np.array([ROOMS[r] for _,r in arm]));g=[np.random.default_rng([s,13]) for s in sd];pick=[np.random.default_rng([s,14]) for s in sd]
    err=np.full((B,NT),np.nan);prog=np.full((B,NT),HOPE);away=np.zeros((B,NT));now=np.array([int(x.integers(NT)) for x in pick]);order=np.stack([x.permutation(NT) for x in pick]);b=np.arange(B)
    for m in range(LIFE):
        rest=rests&(m%4==3);left=(LIFE-m)/LIFE;grasp=np.where(np.isnan(err),1.,np.clip((.75-err)/.75,FLOOR,1));grasp=np.where((how=='equal')[:,None],1.,grasp);worth=np.abs(prog)+PULL*away*grasp*np.where(mortal,left,1.)[:,None]
        for i in range(B):
            e=np.where(np.isnan(err[i]),1.,err[i]);k=how[i];tie=1e-6*pick[i].random(NT)
            if k=='turns':now[i]=order[i,m%NT]
            elif k=='random':now[i]=pick[i].integers(NT)
            elif k=='surprise':now[i]=np.argmax(e+tie)
            elif k in('worth','equal'):now[i]=np.argmax(worth[i]+tie)
            elif k=='told':now[i]=np.argmax((e+.02*away[i]+tie)[:6])
            elif m==0 or e[now[i]]<.15:now[i]=order[i,(list(order[i]).index(now[i])+1)%NT]
        P=paths[b,m,now];d=link(P);was=np.mean([w.C.reshape(B,4,-1)[b,d[:,k],P[:,k+1]]/S for k in range(L-1)],0)
        t=w.moment(P,rest,g);new=1-was                       # how little each arrival was expected from where it came
        go=~rest;old=err[b,now];step=np.where(np.isnan(old),prog[b,now],old-new);i=b[go]
        prog[i,now[i]]+=SMOOTH*(step[i]-prog[i,now[i]]);err[i,now[i]]=new[i];away[go]+=1;away[i,now[i]]=0
        for i in b:rows.append([*arm[i],sd[i],m,'rest' if rest[i] else KIND[now[i]],now[i],*t[i].astype(int),round(float(new[i]),3),'',''])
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
