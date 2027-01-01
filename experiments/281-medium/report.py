from trial import *
import matplotlib.pyplot as plt
def read(name):
    return list(csv.DictReader(open(name+'.csv')))
r=read('results');b=read('bridge')
def values(table,m,t=None):
    match=[row for row in table if row['mode']==m and (t is None or int(row['steps'])==t)]
    assert [int(x['seed']) for x in match]==list(range(1001,1009))
    return np.array([[float(x[j]) for j in list(map(str,range(9)))+['within','across']] for x in match])
for m in ['coupled','no_flux_learning','decay','isolated','cut']:
    z=values(r,m)
    print(m,z.mean(0).round(2),'range d8',z[:,8].min().round(2),z[:,8].max().round(2))
ts=[0,100,400,1200,2400,4800]
fig,ax=plt.subplots(1,2,figsize=(9,4.35))
fig.subplots_adjust(left=.085,right=.97,bottom=.19,top=.73,wspace=.28)
fig.text(.03,.91,'Can distant sites learn a shared representation?',weight='bold',size=16)
fig.text(.03,.815,'Mean prediction error across eight runs. Lower is better.',size=11)
for mode,label,c in [('isolated','No exchange','#888888'),('no_flux_learning','Exchange only','#c64e16'),('coupled','Learning from flow','#007571')]:
    ax[0].plot(range(9),values(r,mode).mean(0)[:9],'-o',label=label,color=c,ms=4)
for mode,label,c in [('single','One link','#c64e16'),('all','All 16 links','#007571')]:
    z=np.array([values(b,mode,t) for t in ts])
    assert np.allclose(z[0],values(r,'cut'))
    print(mode,z.mean(1)[:,[-2,-1]].round(2))
    ax[1].plot(ts,z.mean(1)[:,-1],'-o',label=label,color=c,ms=4)
ax[0].set(xlabel='Distance in grid steps',ylabel='Relative error (%)',xticks=range(0,9,2))
ax[1].set(xlabel='Further learning steps',xticks=[0,1200,2400,3600,4800])
for a,title in zip(ax,['Training on the whole grid','Reconnecting two trained halves']):
    a.set_title(title,loc='left',weight='bold',size=11)
    a.set_ylim(0,170);a.grid(axis='y',alpha=.2);a.legend(frameon=False,fontsize=9)
    a.spines[['top','right']].set_visible(False)
fig.savefig('shared_coordinates.png',dpi=175)
fig.savefig('preview.png',dpi=78)
