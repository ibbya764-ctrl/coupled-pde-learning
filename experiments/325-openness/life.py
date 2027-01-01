"""E325. How much inner activity per contact with the world? Uses the sheet of E324 unchanged (links.py is a copy).

A life of 120 problems. Halfway, the walls move and half the signs change, and the sheet is not told. Between problems the sheet has some quiet steps,
with links fading all the time. Only the amount and kind of quiet activity differ."""
from links import *
def live(seed,kind,amount,fade=.02,rate=.06,n=120,change=60,gap=4,th=None,listens=False,size=None):
    """gap: quiet time between problems, in steps of fading. amount: how many of those steps also hold a wave or a stirring, if kind has one.
    listens: no inner activity while its own surprise is above what is usual. size: turn the links up to a given strength, a control."""
    w1,w2=world(seed,'flipped'),world(seed+50000,'flipped');pq=(np.zeros(LN),np.ones(LN));g=np.random.default_rng([seed,78]);out=[]
    fast=slow=1.;calm=True
    def facts(w,r):
        R,sg,_=w;same=R[A]==R[B];return dict(good=(r*sg[A]*sg[B])[same].mean(),breach=(np.abs(r[~same])>.4).mean())
    for k in range(n):
        w=w1 if k<change else w2;y,at,z=problem(w);r=likeness(pq);r=r if size is None else np.clip(r*size[k]/max(np.abs(r).mean(),1e-9),-.97,.97);S=system('links',r,w,None);x=settle(S,at[:32],z[:32]);e=np.sqrt(np.mean((x-y)**2));own=np.sqrt(np.mean((x[at[32:64]]-z[32:64])**2));v=np.empty(M);v[at]=z;pq=learn(pq,v[A],v[B],rate,NOISE)
        out.append(dict(seed=seed,kind=kind,amount=amount,n=k+1,e=e,calm=calm,size=np.abs(r).mean(),**facts(w,r)))
        fast+=.4*(own-fast);slow+=.05*(own-slow);calm=not listens or fast<1.05*slow                 # its own surprise, lately and usually
        for j in range(gap):
            f=fade;pq=(pq[0]*(1-f),pq[1]+f*(1-pq[1]))
            if kind!='none' and g.random()<amount and calm:pq=quiet(pq,kind,1,int(g.integers(1<<31)),fade=0.,rate=rate,th=th)
    return out
