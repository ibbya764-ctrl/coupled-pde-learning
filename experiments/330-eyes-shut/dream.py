"""E330. Running laws with nothing coming in. A dream is the same running ahead that the sheet does all its life, with the eyes shut.

look      a new pattern, seen once and blurred, settles through even links
course    while it is being shown a change, each place's law takes a course. To imagine, every place relives that course on the new picture. Nobody tells it where one change
          ended and the next began, and it has no rule for combining them
twice     it relives the course a second time, with what it had come to think LATER moments later. Where the two pictures agree it trusts them, and where they do not its
          picture fades. That is all it has for knowing that it is lost
"""
import numpy as np
from links import M,NOISE
from medium import EVEN,LOUD,D,_ahead
from method import SIDE,WIDE
import world
LATER=2;FADE=.25
_LOOK=EVEN@np.linalg.inv(EVEN+NOISE**2*np.eye(M))
def look(seen):return _LOOK@seen
def run(m,laws):
    """laws: one for each moment (places x 20). The picture after the last"""
    m=m.copy();tr=np.zeros((M,2,D));F=np.empty((M,10))
    for w in laws:_ahead(m,w,F,tr,SIDE,LOUD)
    return m
def course(laws,n):
    """n laws taken evenly from the course its law took"""
    return [laws[int(round((k+1)*len(laws)/n))-1] for k in range(n)]
def twice(m,laws,n,fade=FADE):
    """Returns the picture, and how much the two disagree (as a share of the picture)"""
    a=run(m,course(laws,n));b=run(m,course(laws[LATER:]+laws[-1:]*LATER,n));p=(a+b)/2;dis=WIDE@((a-b)**2).sum(1);size=WIDE@(p**2).sum(1)+1e-9;return p*np.clip(1-fade*dis/size,0,1)[:,None],np.sqrt(dis.sum()/size.sum())
def true(v,laws):
    for c in laws:v=world.FRESH*world.move(v,c)
    return v
def wrong(p,v):"""1 is an empty picture""";return np.sqrt(((p-v)**2).sum()/(v**2).sum())
