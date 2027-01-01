from trial import *
def trial2(s):
    train,test,_,_=setup(s,True)
    p,x=train(2400);u,y=test(16)
    cut=np.where(side[p]==side,p,np.arange(N))
    initial=learn(cut,x,8,s,0,.5,gamma=2)
    p,x=train(4800)
    single=np.where((side[p]==side)|((np.minimum(np.arange(N),p)==27)&(np.maximum(np.arange(N),p)==28)),p,np.arange(N))
    rows=[]
    for mode,j in [('single',single),('all',p)]:
        w=initial.copy();prev=0
        for t in [0,100,400,1200,2400,4800]:
            if t:w=learn(j[prev:t],x[prev:t],8,s,0,.5,w,rate=.08,gamma=2)
            prev=t
            rows.append([s,mode,t,*probe(w,u,y)])
    return rows
if __name__=='__main__':
    with Pool(2) as pool,open('bridge.csv','w') as f:
        writer=csv.writer(f);writer.writerow(['seed','mode','steps',*range(9),'within','across'])
        for rows in pool.imap(trial2,range(1001,1009)):writer.writerows(rows);f.flush()
