// bristle brush. stdin: W H seed nstrokes ; per stroke: width t0 t1 dry load npts x y p ... ; out: 3 float planes (cover,time,height)
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
static unsigned long long s_=1; static float rnd(){s_^=s_<<13;s_^=s_>>7;s_^=s_<<17;return (s_>>11)*(1.0/9007199254740992.0);}
static float gs(){return (rnd()+rnd()+rnd()+rnd()-2)*0.9f;}
int W,H; float *C,*T,*Z,*G;
static float hsh(int x,int y){unsigned h=x*374761393u+y*668265263u;h=(h^(h>>13))*1274126177u;return ((h^(h>>16))&0xffffff)/16777215.f;}
static float vn(float x,float y){int i=floorf(x),j=floorf(y);float a=x-i,b=y-j;a=a*a*(3-2*a);b=b*b*(3-2*b);return (hsh(i,j)*(1-a)+hsh(i+1,j)*a)*(1-b)+(hsh(i,j+1)*(1-a)+hsh(i+1,j+1)*a)*b;}
static void put(float x,float y,float r,float v,float t,float z){int x0=floorf(x-r-1),x1=ceilf(x+r+1),y0=floorf(y-r-1),y1=ceilf(y+r+1);
 for(int j=y0;j<=y1;j++)for(int i=x0;i<=x1;i++){if(i<0||j<0||i>=W||j>=H)continue;float d=hypotf(i-x,j-y);float a=r+.5f-d;if(a<=0)continue;if(a>1)a=1;a*=v;int k=j*W+i;
  if(a>.25f&&t<T[k])T[k]=t; if(a>C[k])C[k]=a; if(a>.2f)Z[k]=Z[k]*(1-a*.7f)+z*a*.7f;}}
int main(int ac,char**av){float K=ac>1?atof(av[1]):0; /* 0 = a dry, ragged brush (the photo's edges), 1 = a full, tidy one (the letters) */ int seed,n;if(scanf("%d %d %d %d",&W,&H,&seed,&n)!=4)return 1;s_=seed*7919ull+12345;for(int i=0;i<20;i++)rnd();
 C=calloc(W*H,4);T=malloc(W*H*4);Z=calloc(W*H,4);for(int i=0;i<W*H;i++){T[i]=9;Z[i]=.5;}
 for(int q=0;q<n;q++){float wd,t0,t1,dry,load;int m;scanf("%f %f %f %f %f %d",&wd,&t0,&t1,&dry,&load,&m);float P[64][3];for(int i=0;i<m;i++)scanf("%f %f %f",&P[i][0],&P[i][1],&P[i][2]);
  static float S[20000][4];int L=0; // catmull
  for(int i=0;i<m-1;i++){float*a=P[i?i-1:0],*b=P[i],*c=P[i+1],*d=P[i+2<m?i+2:m-1];float len=hypotf(c[0]-b[0],c[1]-b[1]);int k=len/1.0f+1;for(int j=0;j<k&&L<19990;j++){float t=j/(float)k,t2=t*t,t3=t2*t;for(int e=0;e<3;e++)S[L][e]=.5f*(2*b[e]+(c[e]-a[e])*t+(2*a[e]-5*b[e]+4*c[e]-d[e])*t2+(3*b[e]-a[e]-3*c[e]+d[e])*t3);L++;}}
  if(L<4)continue; float arc=L; int N=wd*(1.15f+.75f*K); float ph=rnd()*1000;
  float slant=dry>0?rnd()*.6f-.3f:0;
  static float nx[20000],ny[20000];for(int i=0;i<L;i++){int a=i>9?i-9:0,b=i+9<L?i+9:L-1;float dx=S[b][0]-S[a][0],dy=S[b][1]-S[a][1],h=hypotf(dx,dy)+1e-6;float ux=-dy/h,uy=dx/h;float c=cosf(slant),s=sinf(slant);nx[i]=ux*c-uy*s;ny[i]=ux*s+uy*c;}
  for(int b=0;b<N;b++){float u=2*(b+.5f)/N-1+gs()*(.03f-.018f*K);float e=fabsf(u);
   float clump=vn(ph+u*7,3.3f)*.62f+vn(ph+u*23,8.1f)*.38f; float ink=load*(.45f+.95f*clump)-(e>.86f?(e-.86f)*2.2f:0)*(1-K); ink+=(1.15f-ink)*K*.75f;
   float st=(rnd()*rnd()*.45f+ vn(ph+u*5,17)*.22f)*wd, en=arc-(rnd()*rnd()*.8f+vn(ph+u*6,29)*.62f)*wd*(dry>0?.35f+dry:0); if(dry<=0)st*=.3f; st*=1-.72f*K; en=arc-(arc-en)*(1-.72f*K);
   float tone=.32f+.5f*vn(ph+u*13,41)+.18f*rnd(); float wob=rnd()*100; float rr=.75f+rnd()*.65f;
   for(int i=st>0?(int)st:0;i<L&&i<en;i++){float s=i/arc;float pr=S[i][2];float w=wd*.5f*pr;
     float x=S[i][0]+nx[i]*u*w+ (vn(wob,i*.012f)-.5f)*wd*.05f, y=S[i][1]+ny[i]*u*w+(vn(wob+9,i*.012f)-.5f)*wd*.05f;
     float left=ink*(1-dry*(1-.62f*K)*powf(s,1.35f)*1.05f); float grain=vn(x*.33f,y*.33f)*.5f+vn(x*.09f+50,y*.09f)*.3f+vn(wob*3,i*.05f)*.35f;
     float v=(left-grain*.62f*(1-.35f*K)+.10f)*4.2f; if(v<=0)continue; if(v>1)v=1; put(x,y,rr*(.8f+.4f*pr),v,t0+(t1-t0)*s,tone);} }
  // spatter thrown off the end, and a little at the start
  int k=dry>0?(3+rnd()*9)*(1-K)-(K>0):0;float dx=S[L-1][0]-S[L>30?L-30:0][0],dy=S[L-1][1]-S[L>30?L-30:0][1],h=hypotf(dx,dy)+1e-6;dx/=h;dy/=h;
  for(int j=0;j<k;j++){float far=rnd()*rnd()*wd*1.5f+wd*.1f,sd=gs()*wd*.75f;float r=.8f+rnd()*rnd()*rnd()*wd*.075f;float x=S[L-1][0]+dx*far-dy*sd,y=S[L-1][1]+dy*far+dx*sd;put(x,y,r,1,t1+.005f,.6f);if(r>2.5)put(x+dx*r*.9f,y+dy*r*.9f,r*.6f,1,t1+.006f,.6f);}
 }
 fwrite(C,4,W*H,stdout);fwrite(T,4,W*H,stdout);fwrite(Z,4,W*H,stdout);return 0;}
