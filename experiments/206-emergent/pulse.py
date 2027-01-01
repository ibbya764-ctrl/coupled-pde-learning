from continuous import *
def pulse(ix,M,hide,tie,mode):
    missing=hide.copy()
    I,W=observe(missing,ix,M)
    for k in range(12):
        J,F,K,_=nonlinear(I,W,10,.6)
        h=np.zeros(256)
        signal=(I>=0).mean(0)
        i,j=np.where(J>=0);v=J[i,j]
        for tick in range(20):
            flow=(h[v]-h[j])*K[i,j]
            lap=np.bincount(j,flow,minlength=256)-np.bincount(v,flow,minlength=256)
            h+=.15*(lap+signal-.4*h)
        if mode=='uncertain':h[:]=1
        if mode=='random':h[:]=0
        # Each eligible receptor integrates a constant current until the first spike.
        drive=(h[None,:]+.01)*(1-K)+.001*tie[k]
        if mode=='random':drive=tie[k]
        pos=np.argmax(np.where(missing,drive,-np.inf))
        missing.ravel()[pos]=False
        I,W=observe(missing,ix,M)
    return nonlinear(I,W)
def run_active(seed):
    rows=[]
    for r,kind,label,ix,M,hide,score in data_for(seed):
        tie=r.random((12,2,256))
        for mode in ['random','uncertain','pulse']:
            J,F,K,_=pulse(ix,M,hide,tie,mode)
            rows.append([seed,kind,label,mode,*score(J,F),K[hide].mean()])
    return rows
if __name__=='__main__':save(run_active,'pulse',head.replace('diagonal','strength'))
