import numpy as np
from system import heat,advance,starts
class Age:
    """Moving cells on age axis. Each entry is (width, conserved mass)."""
    def __init__(self,mode='density',bins=32):
        self.mode=mode;self.cells=[];self.bins=bins
        self.grid=np.linspace(0,.48,bins,dtype=np.float32)[:,None,None]
    def encode(self,d):
        if self.mode in ['mean','recent','all']:return d.astype('f')
        return np.maximum(0,1-np.abs(self.grid-d.astype('f'))*((self.bins-1)/.48))
    def store(self,d):
        self.cells.insert(0,(1,self.encode(d)))
        if self.mode=='recent':
            self.cells=self.cells[:6];return
        if self.mode=='all':return
        if self.mode=='flat':
            if len(self.cells)>1:
                n,v=self.cells.pop()
                self.cells=[(n+1,v+self.cells[0][1])]
            return
        # Keep at most two cells of any given width, merge only adjacent oldest cells.
        i=0
        while i+2<len(self.cells) and self.cells[i][0]==self.cells[i+2][0]:
            w,a=self.cells[i+1];_,b=self.cells[i+2]
            self.cells[i+1:i+3]=[(2*w,a+b)]
            i+=1
    def query(self,d,power=.5):
        if not self.cells:return d.copy()
        widths=np.array([c[0] for c in self.cells])
        ages=widths.cumsum()-widths/2
        age_weight=(1+ages)**(-power)
        values=np.stack([v for w,v in self.cells])
        if self.mode in ['mean','recent','all']:
            candidates=values/widths[:,None,None]
            weights=(age_weight*widths)[:,None,None]
        else:
            candidates=self.grid
            weights=(values*age_weight[:,None,None,None]).sum(0)
        k=weights*np.exp(-.5*((candidates-d)/.028)**2)
        mass=k.sum(0)
        return (d+(k*candidates).sum(0))/(1+mass)
    def payload(self):
        return sum(v.nbytes+8 for _,v in self.cells)
def trust(f,d,m):
    # replay on already-observed frames only
    x,y,t=starts(f,4)
    u=advance(x[None],y[None],np.stack([d,m])[:,None,None],4)
    a,b=heat(((u-t)**2).mean((1,2)),4)
    gain=np.clip((a-b)/(a+b+1e-10)*3+.5,0,1)
    return d+(m-d)*gain
