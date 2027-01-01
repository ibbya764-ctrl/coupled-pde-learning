from pulse import *
def test(job):
    s,kind=job
    w=np.load(f'W_{s}_{kind}_8.npy')
    x,y,r=data(s,kind)
    P=w@T(w)
    rows=[]
    C=edges(w)
    for n in range(3):
        Q=.5*(C@T(C)+(T(C)@C)[nb[3]])
        for mode in ['wave','hop','heat','memory']:
            a=propagate(C,mode,64,Q)
            for t in [8,16,24,32,48,64]:
                for filtered in (0,1):
                    M=a[t]@P if filtered else a[t]
                    rows.append([s,kind,mode,n,filtered,t,*metrics(M,x,y,r,kind==1 and t%16==8)])
        C=react(C)
    return rows
if __name__=='__main__':
    with Pool(3) as pool,open('study.csv','w') as f:
        w=csv.writer(f);w.writerow('seed kind method correction filtered step error signed invariant same reflected'.split())
        for rows in pool.imap(test,[(s,k) for s in range(1102,1113) for k in [0,1,'double']]):w.writerows(rows);f.flush()
