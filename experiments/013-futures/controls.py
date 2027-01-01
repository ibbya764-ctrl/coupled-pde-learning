from experiment import *
from matplotlib import pyplot as plt
def check():
 rows=[]
 for seed in range(12):
    bank=np.load('bank%d_0.04.npz'%seed);K=kernels(bank['traces']);T=bank['times'][12:]
    # One-hot adjacent transitions
    U=np.array([np.eye(9)[[3*a+b,3*b+c]].sum(0) for a,b,c in seq])
    kernels2=np.stack([K[2],U@U.T/2])
    rng=np.random.default_rng(seed+59001)
    for rep in range(24):
        flip=rng.integers(2);F=np.zeros((2,6));adv=np.zeros(2)
        for step in range(192):
            phase=step//64
            i=rng.integers(6);a,b,c=seq[i]
            y=rng.integers(2) if phase==1 else int((b-a)%3==1)^flip^int(phase==2)^int(rng.random()<.15)
            p=np.clip((1+F[:,i])/2,0,1)
            choice=(T[:,0]+p[:,None]*(T[:,1]-T[:,0])).argmin(1)
            w=np.clip(adv/.25,0,1)
            policy=np.rint(5+w*(choice-5)).astype(int)
            for j in range(2):
                rows.append([seed,rep,phase,step%64,j,.5+.5*np.sign(p[j]-.5)*(2*y-1),T[5,y],T[choice[j],y],T[policy[j],y],w[j]])
            adv=.9*adv+.1*(T[5,y]-T[choice,y])
            F+=.45*(2*y-1-F[:,i,None])*kernels2[:,:,i]
 array=np.array(rows).reshape(12,24,3,64,2,-1).mean(3)
 np.savetxt('controls.csv',array.reshape(-1,10),delimiter=',',header='seed,rep,phase,avg_step,onehot,accuracy,equal,planned,gated,weight')
 print(array.mean((0,1))[:,:,5:])
 fig,ax=plt.subplots(1,2,figsize=(10,4),layout='constrained')
 a=np.array(rows).reshape(12,24,192,2,-1).mean((0,1))[:,0,:].reshape(48,4,10).mean(1)
 for axis in ax:
    axis.axvspan(64,128,color='#f6eacd')
    axis.set_xticks([0,64,128,192]);axis.spines[['top','right']].set_visible(False)
    axis.set_xlabel('Trial     /     shading marks random outcomes')
 x=np.arange(2,192,4)
 ax[0].plot(x,a[:,9],color='#007a76',lw=2);ax[0].set(title='Reliance on the forecast',ylim=(0,1))
 for j,n,c in [(7,'Always plan','#a6492c'),(8,'Use feedback','#007a76')]:
    ax[1].plot(x,a[:,6]-a[:,j],label=n,color=c)
 ax[1].axhline(0,color='grey',lw=.8);ax[1].legend(frameon=False)
 ax[1].set(title='Time saved over equal preparation')
 fig.savefig('feedback.png',dpi=160)
if __name__=='__main__':check()
