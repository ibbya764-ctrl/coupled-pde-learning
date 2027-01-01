from pulse import *
def regulate(w,seed,mode='direction',steps=100,rate=.1,batch=8,margin=0):
    # locally generated probes sent to either neighbour and back
    V=w.copy();rng=np.random.default_rng(341000+seed)
    for t in range(steps):
        j=nb[1 if t%2 else 3]
        def project(v,W):return T(W)@(W@v)
        h=T(V)@rng.normal(size=(64,16,batch))
        u=project(h,V)
        back=project(project(h,V[j]),V)
        e=(1-margin)*h-back
        v=project(e,V)
        change=(v@T(u)+u@T(v))/(2*batch)
        if mode=='scalar':change=np.eye(8)*np.trace(change,axis1=1,axis2=2)[:,None,None]/8
        if mode=='unfiltered':change=(e@T(h)+h@T(e))/(2*batch)
        V+=rate*(max(.01,1-t/steps) if mode=='cool' else 1)*(V@change)
    return V
if __name__=='__main__':
    from pilot import score
    d=data(1101,1);w=np.load('W_1101_1_8.npy')
    for n,r,b in [(40,.1,8),(100,.05,8),(250,.02,8),(400,.01,1),(500,.01,8),(200,.03,16),(500,.01,32)]:
        V=regulate(w,1101,steps=n,rate=r,batch=b)
        print(n,r,b,score(w,V,d))
