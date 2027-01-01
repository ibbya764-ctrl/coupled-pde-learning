from learn import *
def controls(pair):
    seed,mode=pair
    snaps,h=train(seed,mode=mode)
    w,B=snaps[-1]
    r=np.random.default_rng(6100000+seed)
    rows=[]
    for name in ['speed','both']:
        c=r.uniform(.65,1.35,(16,16));d=r.uniform(-.25,.25,c.shape)
        if name=='speed':d*=0
        if mode=='linked':d=(c-1)*(.25/.35)
        x,y,a,b,U,V=sample(r,c,d)
        u,v=forecast(a,b,w+infer(x,y,w,B,8)@B)
        err=np.sqrt(((u-U)**2+(v-V)**2).sum((1,2))/(U**2+V**2).sum((1,2)))
        rows.append([seed,mode,name,len(snaps[0][1]),len(B),err.mean()])
    return rows
if __name__=='__main__':
    with Pool(3) as pool:out=pool.map(controls,[(seed,m) for seed in range(1,9) for m in ['cap','linked']])
    with open('controls.csv','w') as f:
        writer=csv.writer(f);writer.writerow('seed mode batch early final error'.split())
        for rows in out:writer.writerows(rows)
