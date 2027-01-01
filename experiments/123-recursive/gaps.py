from holes import betti,np,csv,Pool,pdist,squareform
def trial(seed):
    rng=np.random.default_rng(5700000+seed);rows=[]
    for label,cut in [('closed',0),('narrow_gap',4),('wide_gap',12)]:
        angle=np.arange(cut,196)*np.pi/98
        base=np.c_[np.cos(angle),np.sin(angle)]
        mat=np.linalg.qr(rng.normal(size=(12,12)))[0][:2]
        pts=base@mat+rng.normal(0,.005,(len(base),12))
        for drop in [0,.1,.25]:
            cloud=pts[rng.choice(len(pts),round(len(pts)*(1-drop)),replace=False)]
            D=squareform(pdist(cloud));np.fill_diagonal(D,np.inf)
            spacing=np.median(D.min(1))
            for scale in [2,3,4,5,6,7,8]:
                c,l=betti(D<spacing*scale)
                rows.append([seed,label,drop,scale,c,l,int(c==1 and l==(cut==0))])
    return rows
if __name__=='__main__':
    with Pool(4) as p:res=p.map(trial,range(32))
    with open('gaps.csv','w') as f:
        w=csv.writer(f);w.writerow('seed case missing scale components loops ok'.split())
        for a in res:w.writerows(a)
