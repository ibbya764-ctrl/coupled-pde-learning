import numpy as np, csv, matplotlib.pyplot as plt
def read(prefix,i,dt):
    with open('%s%d_%s.csv'%(prefix,i,dt)) as f:
        return np.array([[float(row[k]) for k in ['correct','latency','broad','none']] for row in csv.DictReader(f)]).reshape(64,5,4)
fig,axes=plt.subplots(1,2,figsize=(10,4),layout='constrained')
names=['No order','Fast','Slow','Mixed','Scrambled']
out=open('results.csv','w')
writer=csv.writer(out);writer.writerow(['task','period','condition','accuracy','latency','gain_vs_blind','lower','upper','wins'])
for ax,prefix in zip(axes,['seed','cycle']):
 a=np.array([read(prefix,i,.04) for i in range(12)])
 b=np.array([read(prefix,i,.02) for i in range(2)])
 print(prefix,'dt MAE',abs(a[:2,:,:,1]-b[:,:,:,1]).mean())
 for name,idx in [('all',np.arange(64)),('stable',np.r_[12:32,44:64]),('switch',np.arange(32,40)),('late',np.arange(44,64))]:
    q=a[:,idx].mean(1)
    print(name,'accuracies, latency, broad, none',q.mean(0)[:,0].round(3),q.mean(0)[:,1].round(3),q.mean(0)[0,2:].round(3))
    for j,model in enumerate(names):
        gains=q[:,0,1]-q[:,j,1]
        lo,hi=np.quantile(gains[np.random.default_rng(13).integers(12,size=(10000,12))].mean(1),[.025,.975])
        writer.writerow([prefix,name,model,*q.mean(0)[j,:2],gains.mean(),lo,hi,(gains>0).sum()])
 for j,color in enumerate(['#494455','#00776d','#c74b1b','#6649a0']):
    s=(a[:,:,j,1]-a[:,:,j,2]).mean(0).reshape(16,4).mean(1)
    ax.plot(np.arange(2.5,65,4),s,'o-',ms=4,label=names[j],color=color)
 ax.axvline(32.5,ls=':',color='0.4');ax.axhline(0,color='0.5',lw=.8)
 ax.set(xlabel='Trial (four-trial averages)',title='Two possible orders' if prefix=='seed' else 'Six orders with random rotation')
 ax.spines[['top','right']].set_visible(False)
axes[0].set_ylabel('Arrival time minus broad preparation')
axes[1].legend(fontsize=8,ncol=2)
fig.suptitle('Lower is faster. The cue association reverses after trial 32.')
fig.savefig('switch.png',dpi=160)
out.close()
