from learn import *
def measure(p):
    x,y=(p-(p.max(0)+p.min(0))/2).T
    phi=np.unwrap(np.arctan2(y,x))
    steps=np.abs(np.diff(phi))
    if np.quantile(steps,.95)>.8:return 'incoherent',0
    span=np.ptp(phi)/(2*np.pi)
    return ('cycle' if span>1.25 else 'unconfirmed'),span
def test(seed):
    r=np.random.default_rng(1840000+seed)
    m=np.load('model%d.npz'%seed);w,B=m['w'],m['B']
    rows=[]
    for noise in [.003,.035]:
        for gap in [0,.02]:
            t=r.uniform(-np.pi,np.pi)+np.arange(64)*2*np.pi*(1-gap)/64
            for mode in ['loop','reflect','random_loop','random_reflect','reversing_loop','shuffle']:
                if mode.startswith('random'):
                    idx=np.cumsum(r.choice([-1,1],512)) + r.integers(64)
                    if mode.endswith('reflect'):idx=63-np.abs(idx%126-63)
                    else:idx%=64
                else:
                    idx=np.arange(512)%64
                    if mode=='reflect':idx[64:]=np.where(np.arange(64,512)//64%2,63-idx[64:],idx[64:])
                    if mode=='reversing_loop':idx=np.where(np.arange(512)//64%2,(-idx)%64,idx)
                    if mode=='shuffle':r.shuffle(idx)
                a=t[idx].reshape(32,16)
                x,y,*_=sample(r,1+.33*np.cos(a),.23*np.sin(a),noise)
                p=infer(x,y,w,B,8).mean(2).reshape(-1,2)
                label,span=measure(p)
                rows.append([seed,noise,gap,mode,label,span])
                if seed==1 and noise==.035 and gap==.02:np.save(mode+'.npy',p)
    return rows
if __name__=='__main__':
    with Pool(3) as pool:out=pool.map(test,range(1,17))
    with open('winding.csv','w') as f:
        writer=csv.writer(f);writer.writerow('seed noise gap mode result span'.split())
        for rows in out:writer.writerows(rows)
