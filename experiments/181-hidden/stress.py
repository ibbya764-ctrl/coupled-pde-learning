from discover import *
def test(seed):
    data,x,y,T,perm,inv=setup(seed)
    r=np.random.default_rng(1860000+seed)
    out=[]
    def score(net,target,name,n):
        p=net.probabilities()
        out.append([seed,name,n,(p.argmax(2)==target).mean(),np.take_along_axis(p,target[...,None],2).mean(),p.max(2).mean()])
    for count in [1,2,4,8]:
        net=Links()
        for i in range(8):net.update(x[i%count],y[i%count])
        score(net,T,'diversity',count)
    # Swap observation wires at half the receivers. The same hidden site relabelling persists.
    j=r.permutation(256)[:128]
    q=np.arange(256);q[j]=np.roll(j,1)
    for mode,decay in [('permanent',1.),('fading',.70)]:
        net=Links()
        for i in range(24):
            net.L*=decay
            net.update(x[i],y[i] if i<12 else y[i][:,q])
            if i+1 in [12,13,14,16,18,20,24]:
                score(net,T if i<12 else T[:,q],mode,i+1)
    return out
if __name__=='__main__':save(test,'stress','seed mode n correct mass confidence')
