#include <math.h>
#include <stdlib.h>
// ortografik; P n*3 sudah dalam piksel (x,y ke bawah,z ke depan), T m*3, id per segitiga
void gb(const float*P,const int*T,int m,const unsigned char*C,const unsigned char*id,int W,int H,float*Z,unsigned char*O,unsigned char*ID){
 for(int t=0;t<m;t++){const float*a=P+3*T[3*t],*b=P+3*T[3*t+1],*c=P+3*T[3*t+2];float ux=b[0]-a[0],uy=b[1]-a[1],uz=b[2]-a[2],vx=c[0]-a[0],vy=c[1]-a[1],vz=c[2]-a[2];float nx=uy*vz-uz*vy,ny=uz*vx-ux*vz,nz=ux*vy-uy*vx,l=sqrtf(nx*nx+ny*ny+nz*nz);if(l<1e-9)continue;float s=(nz<0?-1:1)/l;nx*=s;ny*=s;nz*=s;float L=.35f+.65f*fmaxf(0,(nx*-.45f+ny*-.55f+nz*.7f));float d=ux*vy-uy*vx;if(fabsf(d)<1e-9)continue;
  int x0=fmaxf(0,floorf(fminf(a[0],fminf(b[0],c[0])))),x1=fminf(W-1,ceilf(fmaxf(a[0],fmaxf(b[0],c[0])))),y0=fmaxf(0,floorf(fminf(a[1],fminf(b[1],c[1])))),y1=fminf(H-1,ceilf(fmaxf(a[1],fmaxf(b[1],c[1]))));
  for(int y=y0;y<=y1;y++)for(int x=x0;x<=x1;x++){float px=x+.5f-a[0],py=y+.5f-a[1],u=(px*vy-py*vx)/d,v=(ux*py-uy*px)/d;if(u<-.001f||v<-.001f||u+v>1.002f)continue;float z=a[2]+u*uz+v*vz;int i=y*W+x;if(z>Z[i]){Z[i]=z;ID[i]=id[t];for(int k=0;k<3;k++)O[3*i+k]=C[3*id[t]+k]*L;}}}}
