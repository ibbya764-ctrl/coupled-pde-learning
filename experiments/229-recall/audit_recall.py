from stats import *
def lesion(path):
 a=np.loadtxt(path+'.csv',skiprows=1,delimiter=',')
 scores=[]
 for s in range(1,17):
    b=a[a[:,0]==s,5:].sum(0)
    scores.append(100*np.sqrt(b[:3]/b[3]))
 scores=np.array(scores);print(path,len(a),scores.mean(0))
 for v in [0,2]:
    delta=scores[:,1]-scores[:,v]
    print('same minus',v,delta.mean(),sum(delta>0),np.percentile(delta[np.random.default_rng(232).integers(16,size=(5000,16))].mean(1),[2.5,97.5]))
if __name__=='__main__':
 lesion('lesion')
 d=load('memory')+load('consolidated')
 for m in ['growing','limited','sparse','no_history']:
    print(m,np.round([np.mean(list(val(d,m,c,k).values())) for c,k in [('all',-1),('initial',1),('novel',1)]+[('repeat',k) for k in range(6)]+[('second',1),('long',1)]],2))
 for c in ['novel','repeat','second','long','all']:
    for m in ['no_history','limited','sparse','blend']:diff(d,m,'growing',c,1 if c!='all' else -1)
if __name__=='__main__':
 lesion('lesion2')
 a=load('physical_scores')
 for m in ['growing','limited','no_history','sparse']:
    w=np.array([float(x['wave']) for x in a if x['mode']==m])*100
    if m=='growing':g=w
    print(m,w.mean(),sum(w>g))
