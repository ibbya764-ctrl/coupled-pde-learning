// The sheet of E329 (medium.py, arms 'whole' and 'quick'), and its world (world.py), in the browser. check.js compares it with the Python version.
const N=16,M=256,D=20,NOISE=.4,FRESH=.97,LOUD=4,wrap=i=>(i+N)%N;
const SIDE=Array.from({length:M},(_,p)=>{const y=p>>4,x=p&15;return[wrap(y-1)*N+x,wrap(y+1)*N+x,y*N+wrap(x-1),y*N+wrap(x+1)]});
const gauss=()=>Math.sqrt(-2*Math.log(1-Math.random()))*Math.cos(2*Math.PI*Math.random());
function inverse(A,n){ // of a symmetric positive matrix, by Gauss-Jordan
  const a=Float64Array.from(A),b=new Float64Array(n*n);for(let i=0;i<n;i++)b[i*n+i]=1;
  for(let c=0;c<n;c++){const d=a[c*n+c];for(let j=0;j<n;j++){a[c*n+j]/=d;b[c*n+j]/=d}
    for(let i=0;i<n;i++)if(i!==c){const f=a[i*n+c];if(f)for(let j=0;j<n;j++){a[i*n+j]-=f*a[c*n+j];b[i*n+j]-=f*b[c*n+j]}}}
  return b}
function times(A,B,n){const o=new Float64Array(n*n);for(let i=0;i<n;i++)for(let k=0;k<n;k++){const f=A[i*n+k];if(f)for(let j=0;j<n;j++)o[i*n+j]+=f*B[k*n+j]}return o}
function slide(a){ // weights that move a row of 16 by a, any amount. The finest ripple stays put
  const k=new Float64Array(N);for(let d=0;d<N;d++){let s=0;for(let f=-7;f<8;f++)s+=Math.cos(2*Math.PI*f*(d-a)/N);k[d]=(s+Math.cos(Math.PI*d))/N}return k}
function across(v,o,ky,kx){ // moves part o of every arrow
  const t=new Float64Array(M);for(let y=0;y<N;y++)for(let x=0;x<N;x++){let s=0;for(let d=0;d<N;d++)s+=kx[d]*v[2*(y*N+wrap(x-d))+o];t[y*N+x]=s}
  const u=new Float64Array(M);for(let y=0;y<N;y++)for(let x=0;x<N;x++){let s=0;for(let d=0;d<N;d++)s+=ky[d]*t[wrap(y-d)*N+x];u[y*N+x]=s}return u}
function move(v,[along,up,turn,split]){
  const a=across(v,0,slide(up),slide(along+split)),b=across(v,1,slide(up),slide(along-split)),o=new Float64Array(2*M),c=Math.cos(turn),s=Math.sin(turn);
  for(let p=0;p<M;p++){o[2*p]=c*a[p]-s*b[p];o[2*p+1]=s*a[p]+c*b[p]}return o}
const GRAIN=(()=>{const k=new Float64Array(N);let s=0;for(let d=0;d<N;d++){const e=Math.min(d,N-d);k[d]=Math.exp(-e*e/1.8/1.8);s+=k[d]**2}return k.map(x=>x/Math.sqrt(s))})();
function pattern(){const r=Float64Array.from({length:2*M},gauss),o=new Float64Array(2*M);for(const i of[0,1]){const a=across(r,i,GRAIN,GRAIN);for(let p=0;p<M;p++)o[2*p+i]=a[p]}return o}
function some(n){const a=Array.from({length:M},(_,i)=>i);for(let i=0;i<n;i++){const j=i+Math.floor(Math.random()*(M-i));[a[i],a[j]]=[a[j],a[i]]}return a.slice(0,n)}
class Sheet{
  constructor(S,past){const eye=f=>Float64Array.from({length:D*D},(_,i)=>i%(D+1)?0:f);
    Object.assign(this,{even:S.even,read:S.read,past,m:new Float64Array(2*M),tr:new Float64Array(2*M*D),w:past?Float64Array.from(S.w):new Float64Array(D),V:past?Float64Array.from(S.V.flat()):eye(.05),mean:past?Float64Array.from(S.mean):new Float64Array(D),
      ways:past?Float64Array.from(S.ways.flat()):eye(.1),P:past?S.P:1,shift:past?.1:.06,floor:past?.001:0})}
  link(p,q){return this.even[wrap((p>>4)-(q>>4))*N+wrap((p&15)-(q&15))]}
  ahead(){ // one moment of inner time, in four steps. Traces travel with the picture
    const{m,w}=this,f=new Float64Array(10*M);
    const W=new Float64Array(20);for(let c=0;c<2;c++)for(let o=0;o<2;o++){let a=w[2*c+o];for(let k=0;k<4;k++){const b=w[2*(2+2*k+c)+o];W[4*(1+k)+2*c+o]=b/4;a-=b}W[2*c+o]=a/4}
    for(let s=0;s<4;s++){const tr=this.tr,nt=new Float64Array(tr.length);
      for(let p=0;p<M;p++){const h=10*p;f[h]=m[2*p];f[h+1]=m[2*p+1];for(let k=0;k<4;k++){const q=SIDE[p][k];f[h+2+2*k]=m[2*q]-m[2*p];f[h+3+2*k]=m[2*q+1]-m[2*p+1]}}
      for(let p=0;p<M;p++)for(let o=0;o<2;o++){const t=(2*p+o)*D,t0=2*p*D,t1=t0+D;for(let j=0;j<D;j++)nt[t+j]=tr[t+j]+W[o]*tr[t0+j]+W[2+o]*tr[t1+j];
        for(let k=0;k<4;k++){const q=2*SIDE[p][k]*D,a=W[4*(1+k)+o],b=W[4*(1+k)+2+o];for(let j=0;j<D;j++)nt[t+j]+=a*tr[q+j]+b*tr[q+D+j]}
        for(let i=0;i<10;i++)nt[t+2*i+o]+=f[10*p+i]/4}
      this.tr=nt;
      for(let p=0;p<M;p++){for(let o=0;o<2;o++){let a=0;for(let i=0;i<10;i++)a+=f[10*p+i]*w[2*i+o];m[2*p+o]+=a/4}const a=Math.hypot(m[2*p],m[2*p+1]);if(a>LOUD){m[2*p]*=LOUD/a;m[2*p+1]*=LOUD/a}}}}
  wrong(v){let s=0;for(let i=0;i<2*M;i++)s+=(this.m[i]-v[i])**2;return Math.sqrt(s/2/M)}
  live(v,at,z,learn=true){ // one moment with open eyes. Returns how wrong the expectation was
    const{w,mean,ways,shift:h}=this,X0=new Float64Array(D*D),a=this.past?1:1-h;
    if(!this.past)for(let i=0;i<D;i++)w[i]*=Math.sqrt(a);
    for(let i=0;i<D*D;i++)X0[i]=a*this.V[i]+h*((this.past||i%(D+1)===0?ways[i]:0)+(i%(D+1)?0:this.floor));
    const X=inverse(X0,D),e=new Float64Array(D);for(let i=0;i<D;i++)for(let j=0;j<D;j++)e[i]+=X[i*D+j]*w[j];
    const keep=times(this.V,X,D),row=new Float64Array(D);let tr=this.tr;
    for(let r=0;r<2*M;r++){row.fill(0);for(let i=0;i<D;i++){const f=tr[r*D+i];for(let j=0;j<D;j++)row[j]+=f*keep[i*D+j]}tr.set(row,r*D)}
    this.ahead();tr=this.tr;const m=this.m,err=this.wrong(v),T=at.length,P=this.P,S=new Float64Array(2*T);
    for(let i=0;i<T;i++)for(const o of[0,1])S[2*i+o]=z[2*i+o]-m[2*at[i]+o];
    const r=NOISE**2+P;
    for(let i=0;i<T;i++)for(const o of[0,1]){const t=(2*at[i]+o)*D;let y=S[2*i+o];for(let k=0;k<D;k++)y+=tr[t+k]*w[k];for(let k=0;k<D;k++){const b=tr[t+k]/r;e[k]+=b*y;for(let l=0;l<D;l++)X[k*D+l]+=b*tr[t+l]}}
    const K=new Float64Array(T*T);for(let i=0;i<T;i++)for(let j=0;j<T;j++)K[i*T+j]=P*this.link(at[i],at[j])+(i===j?NOISE**2:0);
    const Ki=inverse(K,T),felt=at.map(p=>tr.slice(2*p*D,2*p*D+2*D)),g=new Float64Array(T);
    for(let p=0;p<M;p++){g.fill(0);for(let i=0;i<T;i++){const b=P*this.link(p,at[i]);for(let j=0;j<T;j++)g[j]+=b*Ki[i*T+j]}
      for(let i=0;i<T;i++){m[2*p]+=g[i]*S[2*i];m[2*p+1]+=g[i]*S[2*i+1];const t=2*p*D,q=felt[i],b=g[i];for(let j=0;j<2*D;j++)tr[t+j]-=b*q[j]}}
    if(T){let s=0;for(const x of S)s+=x*x;this.P=Math.min(1,Math.max(.05,P+.1*(s/2/T-NOISE**2-P)))}
    this.V=inverse(X,D);const d=new Float64Array(D);for(let i=0;i<D;i++){let s=0;for(let j=0;j<D;j++)s+=this.V[i*D+j]*e[j];d[i]=s-w[i];w[i]=s}
    for(let q=0;q<2*M;q++){let s=0;for(let j=0;j<D;j++)s+=tr[q*D+j]*d[j];m[q]+=s}
    if(learn&&this.past){const c=1/1500,u=w.map((x,i)=>x-mean[i]);for(let i=0;i<D;i++){mean[i]+=c*u[i];for(let j=0;j<D;j++)ways[i*D+j]+=c*(u[i]*u[j]-ways[i*D+j])}}
    return err}
  shut(v){this.ahead();this.P+=.06*(1-this.P);return this.wrong(v)} // closed eyes: the law runs, and nothing comes in
  dream(){ // the law wanders in the ways it knows, and random places stir
    if(!this.root){const A=this.past?this.ways:Float64Array.from({length:D*D},(_,i)=>i%(D+1)?0:.1),L=new Float64Array(D*D);for(let j=0;j<D;j++)for(let i=j;i<D;i++){let s=A[i*D+j]+(i===j?1e-9:0);for(let k=0;k<j;k++)s-=L[i*D+k]*L[j*D+k];L[i*D+j]=i===j?Math.sqrt(s):s/L[j*D+j]}this.root=L;this.before=[this.w.slice(),this.V.slice()]}
    const r=Float64Array.from({length:D},gauss);for(let i=0;i<D;i++){let s=0;for(let j=0;j<=i;j++)s+=this.root[i*D+j]*r[j];this.w[i]=this.mean[i]+Math.sqrt(.97)*(this.w[i]-this.mean[i])+Math.sqrt(.03)*s}
    this.tr.fill(0);this.ahead();for(const p of some(16)){const a=.3*gauss(),b=.3*gauss();for(let q=0;q<M;q++){const l=this.link(q,p);this.m[2*q]+=l*a;this.m[2*q+1]+=l*b}}}
  wake(){if(this.root){[this.w,this.V]=this.before;this.root=null;this.P=1}this.tr.fill(0)}
  reading(){return[0,1,2,3].map(k=>{let s=this.read[D][k];for(let i=0;i<D;i++)s+=this.w[i]*this.read[i][k];return s})} // measured from outside
}
