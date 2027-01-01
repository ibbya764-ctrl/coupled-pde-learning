from twist import *
from diagnose import check
def evaluate(job):
    s,kind=job
    train,panel,_,_=setup(s,True,kind)
    p,x=train(2400)
    w=learn(p,x,8,s,b=.5,gamma=2)
    np.save(f'W_{s}_{kind}_8.npy',w)
    X,Y,R=panel(64)
    dest=Y[:,nb[1]].copy()
    seam=[7] if kind=='point' else list(range(3,64,4))
    dest[:,seam]=R[:,nb[1][seam]]
    out=path(X,w,[1])
    e=np.linalg.norm(out-dest,axis=(0,2))/np.linalg.norm(dest,axis=(0,2))*100
    expected=Y.copy()
    if kind=='point':expected[:,:8]=R[:,:8]
    loop=path(X,w,[1]*8)
    v=np.linalg.svd(w,full_matrices=False)[2][:,:4].reshape(8,8,4,8)
    h,q=[np.linalg.slogdet(v@np.roll(v,-1,axis=i).swapaxes(-1,-2))[0] for i in (1,0)]
    squares=h*np.roll(q,-1,axis=1)*q*np.roll(h,-1,axis=0)
    return [s,kind,e[seam].mean(),np.delete(e,seam).mean(),err(loop,expected),err(loop[:,:8],expected[:,:8]),int((squares<0).sum()),*check(w)]
if __name__=='__main__':
    with Pool(2) as pool,open('defects.csv','w') as f:
        wr=csv.writer(f);wr.writerow(['seed','kind','seam','other','loop','row0','squares']+[d+j for d in ['h','v'] for j in ['flips','mean','sd','max','sum']])
        for row in pool.imap(evaluate,[(s,t) for s in range(1101,1113) for t in ['point','double']]):wr.writerow(row);f.flush()
