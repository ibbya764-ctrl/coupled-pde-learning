from analysis import *
import matplotlib.pyplot as plt
z=grouped('study')
a=np.loadtxt('width.csv',delimiter=',',skiprows=1).reshape(11,2,5,4,3,11)
b=np.loadtxt('timing.csv',delimiter=',',skiprows=1).reshape(11,2,5,9)
assert np.allclose(a[:,:,:,0,0,6:],b[:,:,:,4:])
print('Twist nominal error, columns 0 1 2 3 smoothing steps')
print(a[:,1,:,: ,0,6].mean(0).round(2))
print('Twist returned coefficient')
print(a[:,1,:,:,0,7].mean(0).round(2))
print('Untwisted nominal error')
print(a[:,0,:,:,0,6].mean(0).round(2))
fig,axs=plt.subplots(1,2,figsize=(9.8,4.7))
fig.subplots_adjust(left=.078,right=.97,bottom=.215,top=.73,wspace=.26)
fig.text(.03,.91,'Does a wave carry the twist home?',fontsize=17,weight='bold')
fig.text(.03,.817,'Mean relative error at the source over 11 saved fields. Lower is better.',fontsize=11)
for mode,n,f,color,label in [('hop',0,0,'#8a8392','Original relay'),('hop',2,1,'#b05617','Corrected relay'),('wave',2,1,'#007775','Corrected wave')]:
    ts=np.array([8,16,24,32,48,64])
    axs[0].plot(ts/8,[z['1',mode,n,f,t][:,1].mean() for t in ts],'-o',color=color,label=label,ms=4)
for w,color,label in [(0,'#b05617','Single site'),(3,'#007775','Broader pulse')]:
    axs[1].plot(a[0,1,:,w,0,2],a[:,1,:,w,0,6].mean(0),'-o',label=label,color=color,ms=4)
for ax,title,x in zip(axs,['Repeated circuits','First return at different time steps'],['Circuits at one site per step','Nominal sites travelled per step']):
    ax.set_title(title,loc='left',size=11,weight='bold')
    ax.set_xlabel(x);ax.set_ylim(bottom=0);ax.spines[['right','top']].set_visible(False)
    ax.grid(axis='y',alpha=.22);ax.legend(frameon=False,fontsize=9)
axs[0].set_ylabel('Relative error (%)');axs[0].set_ylim(0,70)
fig.text(.03,.042,'Both corrected methods use the same local gain adjustment and input filter.',fontsize=9)
fig.savefig('wave_return.png',dpi=180)
fig.savefig('preview.png',dpi=85)
