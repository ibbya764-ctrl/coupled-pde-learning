"""E325. How much inner activity per contact with the world? Uses the sheet of E324 unchanged (links.py is a copy).

A life of 120 problems. Halfway, the walls move and half the signs change, and the sheet is not told. Between problems the sheet has some quiet steps,
with links fading all the time. Only the amount and kind of quiet activity differ."""
from links import *
def live(seed,kind,amount,fade=.02,rate=.06,n=120,change=60,gap=4,th=None):
    """gap: quiet time between problems, in steps of fading. amount: how many of those steps also hold a wave or a stirring, if kind has one."""
    w1,w2=world(seed,'flipped'),world(seed+50000,'flipped');pq=(np.zeros(LN),np.ones(LN));g=np.random.default_rng([seed,78]);out=[]
    def facts(w,r):
        R,sg,_=w;same=R[A]==R[B];return dict(good=(r*sg[A]*sg[B])[same].mean(),breach=(np.abs(r[~same])>.4).mean())
    for k in range(n):
        w=w1 if k<change else w2;y,at,z=problem(w);r=likeness(pq);S=system('links',r,w,None);e=np.sqrt(np.mean((settle(S,at[:32],z[:32])-y)**2));v=np.empty(M);v[at]=z;pq=learn(pq,v[A],v[B],rate,NOISE)
        out.append(dict(seed=seed,kind=kind,amount=amount,n=k+1,e=e,**facts(w,r)))
        for j in range(gap):
            f=fade;pq=(pq[0]*(1-f),pq[1]+f*(1-pq[1]))
            if kind!='none' and g.random()<amount:pq=quiet(pq,kind,1,int(g.integers(1<<31)),fade=0.,rate=rate,th=th)
    return out
