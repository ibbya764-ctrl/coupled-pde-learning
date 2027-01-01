import numpy as np,csv
def check(z,r):
    D=np.linalg.norm(z[:,None]-z[None,:],axis=2)
    g=[set(np.where(row<=r*D.max())[0])-{i} for i,row in enumerate(D)]
    def add(t,p):
        col=sum(1<<int(k) for k in t)
        while col:
            i=col.bit_length()-1
            if i not in p:
                p[i]=col;return
            col^=p[i]
    p1={};p2={};p3={};edges={};tri={}
    for i in range(len(z)):
        for j in sorted(g[i]):
            if i<j:
                edges[i,j]=len(edges);add([i,j],p1)
    for i,j in edges:
        for k in sorted(g[i]&g[j]):
            if j<k:
                tri[i,j,k]=len(tri);add([edges[i,j],edges[i,k],edges[j,k]],p2)
    for i,j,k in tri:
        for l in g[i]&g[j]&g[k]:
            if l>k:add([tri[i,j,k],tri[i,j,l],tri[i,k,l],tri[j,k,l]],p3)
    return len(z)-len(p1),len(edges)-len(p1)-len(p2),len(tri)-len(p2)-len(p3)
if __name__=='__main__':
    assert check(np.r_[np.eye(3),-np.eye(3)],.8)==(1,0,1)
    with open('surface.csv','w') as f:
        w=csv.writer(f);w.writerow(['seed','radius','b0','b1','b2'])
        for seed in range(801,813):
            z=np.load(f'dense_{seed}.npz')['z']
            for r in [.24,.28,.32]:
                w.writerow([seed,r,*check(z,r)])
