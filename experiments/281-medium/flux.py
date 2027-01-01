from fast import *
train,test,*_=setup(2,True)
p,x=train(2400);u,y=test(8)
for k in [8,16]:
 for b,g in [(.5,.5),(.5,1),(.5,2),(.8,1),(1,1)]:
    w=learn(p,x,k,2,0,b,gamma=g)
    print(k,b,g,measure(w,u,y)[[0,1,4,8]].round(2),np.linalg.svd(w[0],compute_uv=False)[:6].round(2),flush=True)
