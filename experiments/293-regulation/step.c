#include <stdint.h>
void evolve(int T,int K,double *W,int64_t *p,double *x,double decay,double alpha,double rate,double gamma){
 double h[64][16],u[16];
 for(int t=0;t<T;t++,x+=1024,p+=64){
  double eta=rate*(t<T*.75?1:.15);
  for(int i=0;i<64;i++){
   for(int k=0;k<K;k++) h[i][k]=0.;
   for(int j=0;j<16;j++)for(int k=0;k<K;k++)h[i][k]+=x[i*16+j]*W[(i*16+j)*K+k];
  }
  for(int i=0;i<64;i++){
   double den=1.;
   for(int k=0;k<K;k++){u[k]=h[i][k]+alpha*(h[p[i]][k]-h[i][k]);den+=u[k]*u[k];}
   for(int j=0;j<16;j++){
    double *w=W+(i*16+j)*K,err=x[i*16+j];
    for(int k=0;k<K;k++)err-=u[k]*w[k];
    for(int k=0;k<K;k++)w[k]=(1-eta*decay)*w[k]+(eta/den)*(err*u[k]+gamma*x[i*16+j]*(u[k]-h[i][k]));
   }
  }
 }
}
