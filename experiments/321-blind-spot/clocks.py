"""E321, bare version. Parts with private clocks hear the rhythms of things. Everything is in log time, so a ratio is a difference.

What part p reads of beat k of thing i:   y = true log interval + world pace + clock[p] + gain[p]*knob[p] + noise
What it expects:                          E[p,i,k] + w[p]
Fast    E       this thing, this beat
Middle  w       how everything here has been going lately
Deep    knob    the part's own adjustment of its clock
An event reaches one part and its four neighbours, so they can compare what they read.
"""
import numpy as np
SIDE=4;M=SIDE*SIDE;I=9;K=3;HEAR=5
_i=np.arange(M).reshape(SIDE,SIDE)
NB=np.stack([np.roll(_i,s,(0,1)).ravel() for s in((0,1),(0,-1),(1,0),(-1,0))],1)
ADJ=np.zeros((M,M),bool);ADJ[np.arange(M)[:,None],NB]=True
BIRTH=800;AFTER=2400;SIZE=.4;NOISE=.04
def script(seed,change,share=0.,pace=.15,gains='known'):
    """Everything that happens, fixed before any learner lives through it. change: world, drift, thing, nothing, or relay
    (every part drifts once, a quarter of them at a time, each quarter its own way)."""
    r=np.random.default_rng([seed,321]);T=BIRTH+AFTER;s=dict(seed=seed,change=change,share=share)
    s['beats']=np.log(10)+r.normal(0,.5,(I,1))+r.normal(0,.5,(I,K));s['clock']=r.normal(0,.3,M)
    s['centre']=r.integers(M,size=T);s['thing']=r.integers(I-1,size=T)                        # the last thing is the lesson, met by half the parts only
    lev=r.choice([-pace,0,pace],T//40+1);s['world']=np.repeat(lev,40)[:T].copy()
    s['noise']=r.normal(0,NOISE,(T,M,K));s['sign']=r.choice([-1,1]);d=s['sign']*SIZE
    hit=np.zeros(M,bool);hit[r.permutation(M)[:int(round(share*M))]]=True;s['hit']=hit
    s['drift']=np.zeros((T,M));s['tshift']=np.zeros((T,I));s['shift']=d
    if change=='drift':s['drift'][BIRTH:,hit]=d
    if change=='relay':
        hit[:]=True;gr=r.permutation(M)%4
        for k in range(4):s['drift'][BIRTH+k*AFTER//4:,gr==k]=r.choice([-1,1])*SIZE
    if change=='world':s['world'][BIRTH:]+=d
    if change=='thing':s['tshift'][BIRTH:,0]=d
    g=np.ones(M) if gains=='known' else r.choice([-1,1],M)*np.exp(r.normal(0,.4,M));s['gain']=g
    s['taught']=r.permutation(M)<M//2;s['r2']=int(r.integers(1<<31));return s
def live(s,arm,eE=.25,firm=.05,ew=.25,kp=.02,kc=.06,ed=.1,et=.0005,tell='raw'):
    """arm: separate, separate_fast, no_deep, persist, average, average_earned, compare, compare_earned, told.
    firm: how quickly a familiar expectation still bends, when there is a middle layer to take the rest.
    et: how quickly parts get used to a difference between them.
    tell: what neighbours say about an event. raw = how long it took. relation = how each beat compares with the others. none."""
    T=BIRTH+AFTER;r=np.random.default_rng(s['r2']);E=np.full((M,I,K),np.log(10.));w=np.zeros(M);knob=np.zeros(M)
    if arm=='separate':ew=0.
    if arm=='separate_fast':ew=0.;eE=.7
    earned=arm.endswith('_earned');rule=arm.replace('_earned','')
    cnt=np.zeros((M,I));D=np.zeros(M);tr=np.zeros((M,M));met=np.zeros((M,M));gh=np.ones(M);step=np.full(M,.08);trial=np.zeros(M);t0=np.zeros(M);n0=np.zeros(M,int);acc=np.zeros(M)
    start=None;out=dict(err=np.full((T,M),np.nan),knob=np.zeros((T,M)),first=[]);seen=np.zeros((M,I),bool);others=np.zeros(M,int)
    for t in range(T):
        if t==BIRTH:start=knob.copy();seen[:]=False;others[:]=0;out['before']=(E.copy(),w.copy(),tr.copy())
        c=s['centre'][t];who=np.append(NB[c],c);i=s['thing'][t]
        if t<BIRTH and t%8==0:i=I-1;who=who[s['taught'][who]]                                  # the lesson, for taught parts
        if len(who)==0:continue
        if arm=='told' and t>=BIRTH:knob=start-s['drift'][t]/s['gain']
        y=s['beats'][i]+s['tshift'][t,i]+s['world'][t]+(s['clock']+s['drift'][t]+s['gain']*knob)[who,None]+s['noise'][t,who]
        e=y-E[who,i]-w[who,None];out['err'][t,who]=np.abs(e).mean(1)
        if t>=BIRTH:
            new=~seen[who,i]
            for p,n,x in zip(who,new,np.abs(e).mean(1)):
                if n:out['first'].append((int(p),int(i),int(others[p]),float(x)))
            others[who]+=~seen[who,i];seen[who,i]=True
        cnt[who,i]+=1;E[who,i]+=(eE if ew==0 else np.maximum(firm,1/cnt[who,i])[:,None])*e;w[who]+=ew*e.mean(1)
        # comparing what was read of the same event
        ym=y.mean(1) if tell=='raw' else (y-y.mean(1,keepdims=True)).mean(1);df=ym[:,None]-ym[None];near=ADJ[np.ix_(who,who)]&(tell!='none');has=near.any(1)
        ix=np.ix_(who,who);b=df-tr[ix];cmp=np.where(has,(b*near).sum(1)/np.maximum(near.sum(1),1),0.)
        met[ix]+=near;tr[ix]+=near*np.maximum(et if t>=BIRTH//2 else .2,1/np.maximum(met[ix],1))*b
        if t<BIRTH//2:continue                                                                  # parts first get used to one another
        q=who[has];x=cmp[has];D[q]+=ed*(x-D[q])
        if arm=='persist':z=kp*w[who];knob[who]-=z;w[who]-=z
        elif arm=='average':knob[q]-=kc*D[q]
        elif arm=='compare':
            z=np.where(D[q]*w[q]>0,np.sign(w[q])*np.minimum(np.abs(w[q]),np.abs(D[q])),0)*kc;z=np.where(np.abs(D[q])>.05,z,0);knob[q]-=z;w[q]-=z
        elif earned:
            for p,xx in zip(q,x):
                if trial[p]:                                                                     # wait and see whether the nudge did what was predicted
                    acc[p]+=xx;n0[p]+=1
                    if n0[p]==6:
                        g=(acc[p]/6-t0[p])/trial[p]                                              # what moving the knob by one seems to do to the reading
                        want=gh[p];ok=abs(g-want)<.5*abs(want)
                        if ok:step[p]=min(.2,step[p]*1.6)
                        else:knob[p]-=trial[p];w[p]-=gh[p]*trial[p];step[p]=max(.05,step[p]/2)
                        gh[p]+=.5*(g-gh[p]);trial[p]=0;acc[p]=n0[p]=0
                else:
                    acc[p]+=xx;n0[p]+=1
                    if n0[p]==6:
                        b0=acc[p]/6;ov=(b0 if rule=='average' else np.sign(w[p])*min(abs(w[p]),abs(b0)) if b0*w[p]>0 else 0.) if abs(b0)>.05 else 0.;acc[p]=n0[p]=0
                        if ov and abs(gh[p])>.1:
                            h=-np.clip(ov/gh[p],-step[p],step[p]);trial[p]=h;t0[p]=b0;knob[p]+=h;w[p]+=gh[p]*h
        out['knob'][t]=knob
    for t in range(1,T):                                                                        # moments when nobody listened keep the last record
        if not out['knob'][t].any():out['knob'][t]=out['knob'][t-1]
    out['clock_moved']=s['gain']*(knob-start);out.update(E=E,w=w,tr=tr,start=start,end=knob);return out
def teach(s,x):
    """At the end, parts that met the lesson long ago tell parts that never did. Error of what the listener then expects, by kind of message."""
    t=BIRTH+AFTER-1;truth=s['beats'][I-1]+s['world'][t]+(s['clock']+s['drift'][t]+s['gain']*x['end'])[:,None];E,w,tr=x['E'],x['w'],x['tr'];A=s['taught'];o=dict(raw=[],translated=[],relation=[])
    for q in np.nonzero(~A)[0]:
        for p in NB[q]:
            if not A[p]:continue
            m=E[p,I-1]+w[p];o['raw'].append(np.abs(m-truth[q]).mean());o['translated'].append(np.abs(m-tr[p,q]-truth[q]).mean())
            o['relation'].append(np.abs(E[p,I-1]-E[p,:I-1].mean()+E[q,:I-1].mean()+w[q]-truth[q]).mean())
    o={k:np.mean(v) if v else np.nan for k,v in o.items()};o['own']=np.abs(E[A,I-1]+w[A,None]-truth[A]).mean();return o
