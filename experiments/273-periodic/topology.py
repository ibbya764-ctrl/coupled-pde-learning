import numpy as np,csv
def betti(z):
    d=np.linalg.norm(z[:,None]-z[None,:],axis=2)
    d/=d.max()
    edges=np.argwhere(np.triu(d<=.42,1))
    edges=edges[np.argsort(d[tuple(edges.T)])].tolist()
    par=list(range(len(z)))
    def root(i):
        while i!=par[i]:i=par[i]
        return i
    nb=[{} for i in z];pivots={};j=0;cycles=0;out=[]
    for step in range(10,43,2):
        while j<len(edges) and d[tuple(edges[j])]<=step/100:
            u,v=edges[j];a,b=root(u),root(v)
            if a==b:cycles+=1
            else:par[a]=b
            for w in nb[u].keys()&nb[v].keys():
                col=(1<<j)|(1<<nb[u][w])|(1<<nb[v][w])
                while col:
                    i=col.bit_length()-1
                    if i not in pivots:
                        pivots[i]=col;break
                    col^=pivots[i]
            nb[u][v]=nb[v][u]=j;j+=1
        out.append([len(set(map(root,range(len(z))))),cycles-len(pivots)])
    return np.array(out)
if __name__=='__main__':
    with open('betti.csv','w') as f:
        w=csv.writer(f);w.writerow(['seed','radius','components','loops'])
        for seed in range(801,813):
            z=np.load(f'dense_{seed}.npz')['z']
            v=betti(z)
            print(seed,v[:,1])
            for i,(c,b) in enumerate(v):w.writerow([seed,(10+i*2)/100,c,b])
