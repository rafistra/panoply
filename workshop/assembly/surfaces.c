// gcc -O3 -march=native -shared -fPIC -o surfaces.so surfaces.c -lm
#include <math.h>
// a (sudut, satuan sel, melingkar NA), b (baris, satuan sel), r: per titik. I: segitiga. mn,mx: NA*NB
void raster(int nt,const int*I,const float*a,const float*b,const float*r,const unsigned char*ok,int NA,int NB,float*mn,float*mx){
 for(int t=0;t<nt;t++){int i=I[3*t],j=I[3*t+1],k=I[3*t+2];if(!ok[i]||!ok[j]||!ok[k])continue;float A[3]={a[i],a[j],a[k]},B[3]={b[i],b[j],b[k]},R[3]={r[i],r[j],r[k]};
  for(int q=1;q<3;q++){while(A[q]-A[0]>NA*.5f)A[q]-=NA;while(A[q]-A[0]<-NA*.5f)A[q]+=NA;}
  float a0=fminf(A[0],fminf(A[1],A[2])),a1=fmaxf(A[0],fmaxf(A[1],A[2])),b0=fminf(B[0],fminf(B[1],B[2])),b1=fmaxf(B[0],fmaxf(B[1],B[2]));if(a1-a0>NA*.35f)continue;
  float d=(A[1]-A[0])*(B[2]-B[0])-(A[2]-A[0])*(B[1]-B[0]);
  for(int q=0;q<3;q++){int x=((int)lrintf(A[q])%NA+NA)%NA,y=(int)lrintf(B[q]);if(y>=0&&y<NB){float*m=mn+x*NB+y,*M=mx+x*NB+y;if(R[q]<*m)*m=R[q];if(R[q]>*M)*M=R[q];}}
  if(fabsf(d)<1e-9f)continue;
  for(int x=(int)ceilf(a0);x<=(int)floorf(a1);x++)for(int y=(int)ceilf(b0);y<=(int)floorf(b1);y++){if(y<0||y>=NB)continue;
   float u=((x-A[0])*(B[2]-B[0])-(A[2]-A[0])*(y-B[0]))/d,v=((A[1]-A[0])*(y-B[0])-(x-A[0])*(B[1]-B[0]))/d;if(u<-1e-4f||v<-1e-4f||u+v>1.0001f)continue;float s=R[0]+u*(R[1]-R[0])+v*(R[2]-R[0]);int X=((x%NA)+NA)%NA;float*m=mn+X*NB+y,*M=mx+X*NB+y;if(s<*m)*m=s;if(s>*M)*M=s;}}}
