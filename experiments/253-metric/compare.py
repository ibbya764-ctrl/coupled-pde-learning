from report import *
if __name__=='__main__':
    v=read('volume')
    for k in ['16','32','64']:
        for mode in ['raw','hidden','metric','prediction','clean']:
            a=np.array([float(z['dimension']) for z in v if z['mode']==mode and z['k']==k]).reshape(16,6,3)
            print(mode,k,'median',np.median(a,(0,2)).round(2),'circle disc right',((a[:,1]<1.5).mean(),(a[:,2]>=1.5).mean()))
    s=read('ablation')
    for n in [8,32,96]:
        assert np.allclose(get(s,'adaptive',n),get(read('switch'),'adaptive',n))
        for m in ['ungated','instant','temporal','adaptive']:
            print(n,m,np.round(get(s,m,n).mean(0),3))
