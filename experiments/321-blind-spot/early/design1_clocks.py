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
BIRTH=800;AFTER=800;SIZE=.4;NOISE=.04
def script(seed,change,share=0.,pace=.15,gains='known'):
    """Everything that happens, fixed before any learner lives through it. change: world, drift, thing, nothing."""
    r=np.random.default_rng([seed,321]);T=BIRTH+AFTER;s=dict(seed=seed,change=change,share=share)
    s['beats']=np.log(10)+r.normal(0,.5,(I,1))+r.normal(0,.5,(I,K));s['clock']=r.normal(0,.3,M)
    s['centre']=r.integers(M,size=T);s['thing']=r.integers(I-1,size=T)                        # the last thing is the lesson, met by half the parts only
    lev=r.choice([-pace,0,pace],T//40+1);s['world']=np.repeat(lev,40)[:T].copy()
    s['noise']=r.normal(0,NOISE,(T,M,K));s['sign']=r.choice([-1,1]);d=s['sign']*SIZE
    hit=np.zeros(M,bool);hit[r.permutation(M)[:int(round(share*M))]]=True;s['hit']=hit
    s['drift']=np.zeros((T,M));s['tshift']=np.zeros((T,I));s['shift']=d
    if change=='drift':s['drift'][BIRTH:,hit]=d
    if change=='world':s['world'][BIRTH:]+=d
    if change=='thing':s['tshift'][BIRTH:,0]=d
    g=np.ones(M) if gains=='known' else r.choice([-1,1],M)*np.exp(r.normal(0,.4,M));s['gain']=g
    s['taught']=r.permutation(M)<M//2;s['r2']=int(r.integers(1<<31));return s
def live(s,arm,eE=.25,ew=.25,kp=.02,kc=.06,ed=.1,et=.02,probe=(0,10,20,40,80,160,400,799)):
    """arm: separate, separate_fast, no_deep, persist, average, compare, compare_earned, told."""
    T=BIRTH+AFTER;r=np.random.default_rng(s['r2']);E=np.full((M,I,K),np.log(10.));w=np.zeros(M);knob=np.zeros(M)
    if arm=='separate':ew=0.
    if arm=='separate_fast':ew=0.;eE=.7
    D=np.zeros(M);tr=np.zeros((M,M));met=np.zeros((M,M));gh=np.ones(M);step=np.full(M,.03);trial=np.zeros(M);t0=np.zeros(M);n0=np.zeros(M,int);acc=np.zeros(M)
    start=None;out=dict(err=np.full((T,M),np.nan),knob=np.zeros((T,M)),first=[]);seen=np.zeros((M,I),bool);others=np.zeros(M,int)
    for t in range(T):
        if t==BIRTH:start=knob.copy();seen[:]=False;others[:]=0;out['before']=(E.copy(),w.copy(),tr.copy())
        c=s['centre'][t];who=np.append(NB[c],c);i=s['thing'][t]
        if t<BIRTH and t%8==0:i=I-1;who=who[s['taught'][who]]                                  # the lesson, for taught parts
        if len(who)==0:continue
        if arm=='told' and t>=BIRTH:knob=start-np.where(s['hit'],s['shift'] if s['change']=='drift' else 0,0)/s['gain']
        y=s['beats'][i]+s['tshift'][t,i]+s['world'][t]+(s['clock']+s['drift'][t]+s['gain']*knob)[who,None]+s['noise'][t,who]
        e=y-E[who,i]-w[who,None];out['err'][t,who]=np.abs(e).mean(1)
        if t>=BIRTH:
            new=~seen[who,i]
            for p,n,x in zip(who,new,np.abs(e).mean(1)):
                if n:out['first'].append((int(p),int(i),int(others[p]),float(x)))
            others[who]+=~seen[who,i];seen[who,i]=True
        E[who,i]+=eE*e;w[who]+=ew*e.mean(1)
        # comparing what was read of the same event
        ym=y.mean(1);df=ym[:,None]-ym[None];near=ADJ[np.ix_(who,who)];has=near.any(1)
        ix=np.ix_(who,who);b=df-tr[ix];cmp=np.where(has,(b*near).sum(1)/np.maximum(near.sum(1),1),0.)
        met[ix]+=near;tr[ix]+=near*np.maximum(et if t>=BIRTH//2 else .2,1/np.maximum(met[ix],1))*b
        if t<BIRTH//2:continue                                                                  # parts first get used to one another
        q=who[has];x=cmp[has];D[q]+=ed*(x-D[q])
        if arm=='persist':z=kp*w[who];knob[who]-=z;w[who]-=z
        elif arm=='average':knob[q]-=kc*D[q]
        elif arm=='compare':
            z=np.where(D[q]*w[q]>0,np.sign(w[q])*np.minimum(np.abs(w[q]),np.abs(D[q])),0)*kc;z=np.where(np.abs(D[q])>.05,z,0);knob[q]-=z;w[q]-=z
        elif arm=='compare_earned':
            for p,xx in zip(q,x):
                if trial[p]:                                                                     # wait and see whether the nudge did what was predicted
                    acc[p]+=xx;n0[p]+=1
                    if n0[p]==6:
                        g=(acc[p]/6-t0[p])/trial[p]                                              # what moving the knob by one seems to do to the reading
                        want=gh[p];ok=abs(g-want)<.5*abs(want)
                        if ok:step[p]=min(.2,step[p]*1.6)
                        else:knob[p]-=trial[p];w[p]-=gh[p]*trial[p];step[p]=max(.03,step[p]/2)
                        gh[p]+=.5*(g-gh[p]);trial[p]=0;acc[p]=n0[p]=0
                else:
                    acc[p]+=xx;n0[p]+=1
                    if n0[p]==6:
                        b0=acc[p]/6;ov=np.sign(w[p])*min(abs(w[p]),abs(b0)) if b0*w[p]>0 and abs(b0)>.05 else 0.;acc[p]=n0[p]=0
                        if ov and abs(gh[p])>.1:
                            h=-np.clip(ov/gh[p],-step[p],step[p]);trial[p]=h;t0[p]=b0;knob[p]+=h;w[p]+=gh[p]*h
        out['knob'][t]=s['gain']*(knob-(start if start is not None else knob))
    # fill clock record for skipped steps
    X=out['knob'][BIRTH:];out['clock_moved']=s['gain']*(knob-start);out['E']=E;out['w']=w;out['tr']=tr;out['D']=D;return out
