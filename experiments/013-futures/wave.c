#include <math.h>
#define N 4096
double wave(const double *d,int src,double dt,double *m){
 double v[N]={0},u[N],w[N]={0},cx[N],cy[N];
 int sx[]={48,32,16,32},sy[]={32,48,32,16};
 for(int i=0;i<N;i++){
 int x=(i%64)-sx[src],y=i/64-sy[src];
 v[i]=x*x+y*y<=9;
 cx[i]=(d[i]+d[(i&~63)|((i+1)&63)])*.5;
 cy[i]=(d[i]+d[(i+64)&4095])*.5;
 m[i]=0;
 }
 double prev=0,hit=32;
 for(int n=0;n*dt<32;n++){
 double h=0;
 for(int y=-2;y<=2;y++)for(int x=-2;x<=2;x++)if(x*x+y*y<=4)h+=v[2080+64*y+x]/13;
 if(!isfinite(h))return -1;
 if(h>.5 && hit==32){hit=dt*(n-1+(.5-prev)/(h-prev));}
 prev=h;
 for(int i=0;i<N;i++){
 int l=(i&~63)|((i-1)&63),r=(i&~63)|((i+1)&63),a=(i-64)&4095,b=(i+64)&4095;
 double z=v[i],flux=cx[i]*(v[r]-z)+cx[l]*(v[l]-z)+cy[i]*(v[b]-z)+cy[a]*(v[a]-z);
 u[i]=z+dt*(flux+4*z*(1-z)*(z-.16)-w[i]);
 w[i]+=dt*.025*(z-2*w[i]);
 m[i]+=dt*(.1*z*z*(1-m[i])-.003*m[i]);
 }
 for(int i=0;i<N;i++)v[i]=u[i];
 }
 return hit;
}
