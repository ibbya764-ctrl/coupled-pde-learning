"""E323. Learning how to learn: a lesson that is only ever felt in how the next thing is learned.

64 places. A problem is a pattern of levels over the places, met one noisy touch at a time. Every problem starts from nothing:
no old answer is kept. Surprise at place i does not stay there. It travels to every place j along a path G[j,i] and shifts what is expected there.
Two things change slowly from problem to problem, and both are part of the medium:
  G   the paths. Places whose expectations ended up moving together become joined, places that moved oppositely become joined with a sign
  s   how far each place trusts a touch. If a second touch here disagrees with the first, touches here are worth less
In `notices` the medium also keeps watch on its own way of learning: at every touch it compares what travelled surprise had led it to
expect here with what touches here alone would have, and listens to the paths as far as they have lately been the better guide.
Within a problem a path tires as it is used: the path j-k weakens by the product of what has just arrived at j and at k.
"""
import numpy as np
M=64;T=96;PRIVATE=.25;MODES=3;_y,_x=np.divmod(np.arange(M),8);_g=lambda a:np.minimum(np.abs(a[:,None]-a[None]),8-np.abs(a[:,None]-a[None]));DIST=_g(_y)+_g(_x)
LIFE=dict(shared=('A',)*30+('B',)*30+('A',)*10,nothing=('X',)*70)
def problems(seed,life):
    """A and B each mix their own three hidden patterns in new amounts every time. Two X problems have nothing in common."""
    r=np.random.default_rng([seed,323]);F={k:r.normal(0,1,(M,MODES))*np.sqrt((1-PRIVATE**2)/MODES) for k in 'AB'};noise=np.where(r.permutation(M)<M//2,.3,1.2);out=[]
    for k in LIFE[life]:
        y=r.normal(0,1,M) if k=='X' else F[k]@r.normal(0,1,MODES)+PRIVATE*r.normal(0,1,M)
        at=np.concatenate([r.permutation(M),r.permutation(M)])[:T];out.append(dict(kind=k,y=y,at=at,seen=y[at]+noise[at]*r.normal(0,1,T)))
    return out,F,noise
ARMS={'alone':{},'neighbours':dict(near=True),'old_answers':dict(carry=.2),'trust':dict(trust=True),'paths':dict(mu=(.08,)),'both':dict(mu=(.08,),trust=True),
    'both_fast':dict(mu=(.3,),trust=True),'both_slow':dict(mu=(.02,),trust=True),'both_depths':dict(mu=(.3,.08,.02),trust=True),'no_tiring':dict(mu=(.08,),trust=True,tire=False),'notices':dict(mu=(.3,.08,.02),trust=True,notice=True),'rearranged':dict(mu=(.3,.08,.02),trust=True,rearranged=True),'told':dict(told=True)}
def live(seed,arm,life='shared',near=False,carry=0.,trust=False,mu=(),tire=True,told=False,notice=False,rearranged=False,keep=False):
    P,F,noise=problems(seed,life);S=.765*np.ones(M)                                         # trust starts at the average reliability of a touch
    GG=np.stack([np.eye(M)]*max(1,len(mu)));mem=np.zeros(M);ev=0.;mix=np.random.default_rng([seed,9]).permutation(M);out=[];snap=[]
    for n,p in enumerate(P):
        G=GG.mean(0)
        if rearranged:G=G[np.ix_(mix,mix)]                                                  # the same paths, just as strong, joining the wrong places
        if near:G=np.exp(-DIST/1.5)
        if told:S=noise**2;G=np.eye(M) if p['kind']=='X' else F[p['kind']]@F[p['kind']].T+PRIVATE**2*np.eye(M)
        x=mem.copy();own=np.zeros(M);P0=np.ones(M);w=1.;Q=G.copy();err=[];seen=np.full(M,np.nan)
        for t in range(T):
            i=p['at'][t];
            if notice:w=1/(1+np.exp(-ev))                                                   # how far to listen to what travelled, rather than only to touches here
            v=x if not notice else w*x+(1-w)*own
            err.append(np.sqrt(np.mean((v-p['y'])**2)))
            if notice:
                a=p['seen'][t];ev=.98*ev+((a-own[i])**2-(a-x[i])**2)/2/(1+S[i]);q=P0[i]/(P0[i]+S[i]);own[i]+=q*(a-own[i]);P0[i]*=1-q
            g=Q[:,i]/(Q[i,i]+S[i]);x=x+g*(p['seen'][t]-x[i])
            if tire:Q-=np.outer(g,Q[i])
            if trust and not np.isnan(seen[i]):S[i]+=.15*((p['seen'][t]-seen[i])**2/2-S[i])
            seen[i]=p['seen'][t]
        v=x if not notice else w*x+(1-w)*own;err.append(np.sqrt(np.mean((v-p['y'])**2)));mem=mem+carry*(x-mem)
        for k,m in enumerate(mu):GG[k]+=m*(np.outer(x,x)+np.diag(np.diag(Q))*1.-GG[k])        # what moved together, plus how unsure each place still is
        out.append(dict(seed=seed,life=life,arm=arm,n=n+1,kind=p['kind'],e16=err[16],e32=err[32],mean=np.mean(err[:65]),end=err[-1],w=w))
        if keep:snap.append((GG.mean(0).copy(),S.copy()))
    return (out,snap,F,noise) if keep else out
