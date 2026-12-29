// kain penutup kuda: XPBD, tabrakan ke medan jarak yang berubah tiap bingkai, lipatan tidak saling menembus
// gcc -O3 -march=native -ffast-math -shared -fPIC -o tutup.so tutup.c -lm
#include <math.h>
#include <stdlib.h>
#include <string.h>
typedef float F;
static inline F smp(const F*g,const int*N,const F*o,F h,const F*p,F*gr){F u[3];int i[3];for(int k=0;k<3;k++){u[k]=(p[k]-o[k])/h;if(u[k]<0||u[k]>N[k]-1.001f)return 9;i[k]=(int)u[k];u[k]-=i[k];}
  int a=N[1]*N[2],b=N[2];const F*q=g+i[0]*a+i[1]*b+i[2];F c0=q[0],c1=q[1],c2=q[b],c3=q[b+1],c4=q[a],c5=q[a+1],c6=q[a+b],c7=q[a+b+1],x=u[0],y=u[1],z=u[2];
  F e0=c0+(c1-c0)*z,e1=c2+(c3-c2)*z,e2=c4+(c5-c4)*z,e3=c6+(c7-c6)*z,f0=e0+(e1-e0)*y,f1=e2+(e3-e2)*y;
  if(gr){gr[0]=f1-f0;gr[1]=(e1-e0)*(1-x)+(e3-e2)*x;gr[2]=((c1-c0)*(1-y)+(c3-c2)*y)*(1-x)+((c5-c4)*(1-y)+(c7-c6)*y)*x;}
  return f0+(f1-f0)*x;}
static inline unsigned hs(int x,int y,int z){return ((unsigned)x*73856093u)^((unsigned)y*19349663u)^((unsigned)z*83492791u);}
// medan: nb bingkai; pin: nb*nv*3 ; pk: 0 bebas .. 1 terikat
void tutup(F*x,int n,const int*e,const F*l0,const F*ck,const F*tk,int ne,const F*G,const int*N,const F*o,F gh,int nb,const F*pin,const F*pk,const F*x0,F tebal,F ts,int sB,int tenang,F grav,F gesek,F redam){
  F*v=calloc(n*3,sizeof(F)),*p=malloc(n*3*sizeof(F));int NG=N[0]*N[1]*N[2],M=1<<16;int*kep=malloc(M*sizeof(int)),*lj=malloc(n*sizeof(int));F dt=1.f/600;
  int total=(nb-1)*sB+tenang;
  for(int s=0;s<total;s++){F t=nb>1?fminf((F)(s+1)/sB,nb-1):0;int b=(int)t;if(b>nb-2)b=nb>1?nb-2:0;F w=nb>1?t-b:0;const F*g0=G+(size_t)b*NG,*g1=nb>1?g0+NG:g0;F gv=grav*fminf(1.f,(s+1)/150.f);
    F rd=(s>total-tenang/2)?redam*2.5f:redam;
    for(int i=0;i<n;i++){v[i*3+1]-=gv*dt;for(int k=0;k<3;k++){v[i*3+k]*=1-rd;F a=v[i*3+k];if(a>4)a=4;if(a<-4)a=-4;v[i*3+k]=a;p[i*3+k]=x[i*3+k]+a*dt;}}
    for(int it=0;it<2;it++)for(int q=0;q<ne;q++){int a=e[q*2],c=e[q*2+1];F wa=1-pk[a],wc=1-pk[c],W=wa+wc;if(W<1e-6f)continue;F*A=p+a*3,*B=p+c*3,d[3]={B[0]-A[0],B[1]-A[1],B[2]-A[2]},l=sqrtf(d[0]*d[0]+d[1]*d[1]+d[2]*d[2])+1e-9f,C=l-l0[q],k=C>0?tk[q]:ck[q];if(k==0)continue;F f=k*C/(l*W);for(int m=0;m<3;m++){A[m]+=d[m]*f*wa;B[m]-=d[m]*f*wc;}}
    if(ts>0&&s%2==0){memset(kep,-1,M*sizeof(int));for(int i=0;i<n;i++){unsigned h=hs(floorf(p[i*3]/ts),floorf(p[i*3+1]/ts),floorf(p[i*3+2]/ts))&(M-1);lj[i]=kep[h];kep[h]=i;}
      for(int i=0;i<n;i++){int X=floorf(p[i*3]/ts),Y=floorf(p[i*3+1]/ts),Z=floorf(p[i*3+2]/ts);for(int a=-1;a<2;a++)for(int b2=-1;b2<2;b2++)for(int c=-1;c<2;c++){for(int j=kep[hs(X+a,Y+b2,Z+c)&(M-1)];j>=0;j=lj[j])if(j<i){F d[3]={p[i*3]-p[j*3],p[i*3+1]-p[j*3+1],p[i*3+2]-p[j*3+2]},r=d[0]*d[0]+d[1]*d[1]+d[2]*d[2];if(r>=ts*ts||r<1e-12f)continue;F u[3]={x0[i*3]-x0[j*3],x0[i*3+1]-x0[j*3+1],x0[i*3+2]-x0[j*3+2]},r0=u[0]*u[0]+u[1]*u[1]+u[2]*u[2];if(r0<ts*ts*4)continue;F wi=1-pk[i],wj=1-pk[j],W=wi+wj;if(W<1e-6f)continue;r=sqrtf(r);F f=.45f*(ts-r)/(r*W);for(int m=0;m<3;m++){p[i*3+m]+=d[m]*f*wi;p[j*3+m]-=d[m]*f*wj;}}}}}
    for(int i=0;i<n;i++){F*P=p+i*3,gr[3],ga[3];if(pk[i]>0){const F*q0=pin+(size_t)b*n*3+i*3,*q1=nb>1?q0+n*3:q0;for(int m=0;m<3;m++){F q=q0[m]*(1-w)+q1[m]*w;P[m]+=(q-P[m])*pk[i];}if(pk[i]>.99f)continue;}
      F d=smp(g0,N,o,gh,P,gr);if(w>0){F d2=smp(g1,N,o,gh,P,ga);d=d*(1-w)+d2*w;for(int m=0;m<3;m++)gr[m]=gr[m]*(1-w)+ga[m]*w;}
      if(d<tebal){F l=sqrtf(gr[0]*gr[0]+gr[1]*gr[1]+gr[2]*gr[2])+1e-9f,j=fminf(tebal-d,.02f);for(int m=0;m<3;m++)P[m]+=gr[m]/l*j;for(int m=0;m<3;m++)P[m]-=(P[m]-x[i*3+m])*gesek;d=smp(w>.5f?g1:g0,N,o,gh,P,gr);if(d<tebal*.6f){l=sqrtf(gr[0]*gr[0]+gr[1]*gr[1]+gr[2]*gr[2])+1e-9f;for(int m=0;m<3;m++)P[m]+=gr[m]/l*(tebal*.6f-d);}}
      if(P[1]<.02f)P[1]=.02f;}
    for(int i=0;i<n*3;i++){v[i]=(p[i]-x[i])/dt;x[i]=p[i];}}
  free(v);free(p);free(kep);free(lj);}
