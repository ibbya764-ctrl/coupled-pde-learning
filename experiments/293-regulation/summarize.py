from pulse import *
r=list(csv.DictReader(open('mass.csv')))
def score(k,m,d,field='error'):
    x=[a for a in r if a['kind']==str(k) and a['method']==m and a['disturbed']==str(d)]
    assert [int(y['seed']) for y in x]==np.repeat(np.arange(1301,1313),6).tolist()
    return np.array([float(y[field]) for y in x]).reshape(12,6)
if __name__=='__main__':
    for k in [1,0]:
        for d in [0,1]:
            for m in ['designed','loading','both','direction']:
                print(k,d,m,score(k,m,d).mean(0).round(2),score(k,m,d,'unstable')[:,0].sum())
            diff=score(k,'designed',d)-score(k,'both',d)
            print('wins', (diff>0).sum(0))
