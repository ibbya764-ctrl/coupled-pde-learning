import numpy as np, matplotlib.pyplot as plt
from matplotlib.collections import LineCollection
z=np.load('example.npz')
def borders(M):
    E=set()
    for i in range(256):
        y,x=divmod(i,16)
        if x<15 and M[i,i+1]<=.02:E.add(((x+1,y),(x+1,y+1)))
        if y<15 and M[i,i+16]<=.02:E.add(((x,y+1),(x+1,y+1)))
    return E
fig,ax=plt.subplots(2,3,figsize=(9,6.8),layout='constrained')
for row,(m,n,title) in enumerate([('P','R','Small regions'),('Q','T','Larger regions')]):
 a,b=borders(z[m]),borders(z[n])
 for j in range(3):
    h=ax[row,j];h.set(xticks=[],yticks=[],xlim=(0,16),ylim=(16,0));h.set_aspect('equal')
    h.set_facecolor('#f2f6f8')
    if j==0:h.set_ylabel(title,fontsize=12)
    if row==0:h.set_title(['Hidden structure','Learned links','Boundary differences'][j],fontsize=12)
    if j<2:h.add_collection(LineCollection(list([a,b][j]),colors='#173e58',linewidths=1.6))
    else:
        for e,color in [(a&b,'#bdcbd3'),(a-b,'#d05b0c'),(b-a,'#7043a6')]:
            h.add_collection(LineCollection(list(e),colors=color,linewidths=2.8 if color!='#bdcbd3' else 1.5))
        h.set_xlabel(f'{len(a-b)} missed   /   {len(b-a)} extra')
fig.suptitle('Two levels of feedback inferred from motion',fontsize=16,weight='bold')
fig.supxlabel('First fresh layout. Orange marks missed boundaries, purple marks extra ones. Wraparound edges omitted.',fontsize=10)
fig.savefig('hierarchy.png',dpi=165);fig.savefig('small.png',dpi=72)
