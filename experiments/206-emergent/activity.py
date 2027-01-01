from field import *
def heat(I,diffusion):
    seen=(I>=0)
    # Known signals sustain activation. No coordinate axes or node scores.
    src=seen.mean(0)
    a=np.zeros(len(src))
    i,j=np.where(seen);k=I[i,j]
    for tick in range(32):
        flow=a[k]-a[j]
        lap=np.bincount(j,flow,minlength=len(a))-np.bincount(k,flow,minlength=len(a))
        a+=.15*(diffusion*lap+src-.4*a)
    return a
def select(ix,M,hide,tie,mode):
    missing=hide.copy()
    for k in range(12):
        I,W=observe(missing,ix,M)
        a=heat(I,0 if mode=='local' else 1)
        if mode=='random':a*=0
        # Common threshold, sustained local drive and infinitesimal tie noise.
        drive=np.where(missing,.01+a[None,:]+tie[k]*1e-6,0)
        missing.ravel()[np.argmax(drive)]=False
    return feedback(*observe(missing,ix,M))
def run_active(seed):
    rows=[]
    for r,kind,label,ix,M,hide,score in data_for(seed):
        tie=r.random((12,2,256))
        for mode in ['random','local','heat']:
            J,F,C=select(ix,M,hide,tie,mode)
            rows.append([seed,kind,label,mode,*score(J,F),np.trace(C)])
    return rows
if __name__=='__main__':save(run_active,'activity',head)
