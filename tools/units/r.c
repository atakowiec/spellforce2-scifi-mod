#include <math.h>
// v: x,y(px),1/w per vertex; uv; lit(3)
void tri(int nf,const int*F,const float*v,const float*uv,const float*lit,const unsigned char*tex,int tw,int th,int W,int H,float*z,float*out,int flat){
 for(int f=0;f<nf;f++){const int*a=F+3*f;const float*A=v+3*a[0],*B=v+3*a[1],*C=v+3*a[2];
  float d=(B[0]-A[0])*(C[1]-A[1])-(C[0]-A[0])*(B[1]-A[1]); if(!flat&&d<=0)continue; if(fabsf(d)<1e-6f)continue;
  int x0=fmaxf(0,floorf(fminf(A[0],fminf(B[0],C[0])))),x1=fminf(W-1,ceilf(fmaxf(A[0],fmaxf(B[0],C[0])))),y0=fmaxf(0,floorf(fminf(A[1],fminf(B[1],C[1])))),y1=fminf(H-1,ceilf(fmaxf(A[1],fmaxf(B[1],C[1]))));
  for(int y=y0;y<=y1;y++)for(int x=x0;x<=x1;x++){float px=x+.5f,py=y+.5f;float b=((px-A[0])*(C[1]-A[1])-(C[0]-A[0])*(py-A[1]))/d,c=((B[0]-A[0])*(py-A[1])-(px-A[0])*(B[1]-A[1]))/d,q=1-b-c; if(b<0||c<0||q<0)continue;
   float iw=q*A[2]+b*B[2]+c*C[2];int i=y*W+x; if(flat){out[3*i]=.055f;out[3*i+1]=.065f;out[3*i+2]=.07f;continue;} if(iw<=z[i])continue;z[i]=iw;
   float wa=q*A[2]/iw,wb=b*B[2]/iw,wc=c*C[2]/iw; float u=wa*uv[2*a[0]]+wb*uv[2*a[1]]+wc*uv[2*a[2]],t=wa*uv[2*a[0]+1]+wb*uv[2*a[1]+1]+wc*uv[2*a[2]+1];
   int tx=((int)(u*tw)%tw+tw)%tw,ty=((int)(t*th)%th+th)%th;const unsigned char*T=tex+4*(ty*tw+tx);
   for(int k=0;k<3;k++){float l=wa*lit[3*a[0]+k]+wb*lit[3*a[1]+k]+wc*lit[3*a[2]+k];if(T[3])l=1;float s=T[k]/255.f;out[3*i+k]=fminf(1,s*s*l);}}}}
