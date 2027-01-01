import numpy as np, matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Line3DCollection
fig=plt.figure(figsize=(10,5),facecolor='#fafafa')
a=fig.add_axes([.06,.19,.38,.62]);b=fig.add_axes([.485,.09,.51,.83],projection='3d')
fig.suptitle('Which transformations behave alike?',fontsize=18,weight='bold',y=.975)
fig.text(.25,.83,'One cycle  ·  64 rotations',ha='center',weight='bold',fontsize=12)
fig.text(.74,.83,'Two cycles  ·  256 phase pairs',ha='center',weight='bold',fontsize=12)
z=np.load('ring.npz');p=z['points'];q=z['around']
a.plot(*p[np.r_[q,q[0]]].T,c='#39556d');a.scatter(*p.T,c=z['angle'],cmap='twilight',s=45,zorder=3)
a.axis('equal');a.axis('off')
z=np.load('torus.npz');u,v=z['grid'].T*np.pi/8
p=np.array([(2+np.cos(v))*np.cos(u),(2+np.cos(v))*np.sin(u),np.sin(v)]).T
edges=[[p[i],p[j]] for i,row in enumerate(z['idx']) for j in row if i<j]
b.add_collection3d(Line3DCollection(edges,colors='#345579',linewidths=.9,alpha=.75))
b.scatter(*p.T,c=v,cmap='viridis',s=14,depthshade=False)
b.set_box_aspect([6,6,2],zoom=1.2);b.view_init(38,28);b.set_axis_off()
for ax in (a,b):ax.set_facecolor('#fafafa')
fig.text(.25,.135,'Projection of measured responses',ha='center',fontsize=11)
fig.text(.74,.135,'Inferred links on a supplied torus layout',ha='center',fontsize=11)
fig.text(.5,.045,'Colours show one hidden angle for reference. The learner only receives response coordinates.',ha='center',fontsize=10)
fig.savefig('concept_geometry.png',dpi=170);fig.savefig('small.png',dpi=72)
