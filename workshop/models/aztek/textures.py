# tekstur buatan sendiri: helai bulu, bidang bulu perisai cuexyo, anyaman bambu, dan kayu ek
import numpy as np,cv2,os
D='/home/claude/zirah/page/armours/aztek/'; os.makedirs(D,exist_ok=True); rng=np.random.default_rng(1519)
nz=lambda h,w,sx,sy=None:(lambda x:x/x.std())(cv2.GaussianBlur(rng.standard_normal((h,w)).astype(np.float32),(0,0),sigmaX=sx,sigmaY=sy or sx))
def tulis(f,im,q=84): open(D+f,'wb').write(cv2.imencode('.jpg',np.clip(im[...,::-1],0,255).astype(np.uint8),[1,q])[1].tobytes())
def normal(f,h,k,q=80): gx,gy=cv2.Sobel(h,cv2.CV_32F,1,0,ksize=3)/8*k,cv2.Sobel(h,cv2.CV_32F,0,1,ksize=3)/8*k; n=np.stack([-gx,gy,np.ones_like(h)],-1); n/=np.linalg.norm(n,axis=-1,keepdims=True); tulis(f,(n*.5+.5)*255,q)
def serat(u,v,n):      # garis serat bulu miring 45 derajat dari tulang tengah, u -1..1, v 0..1 pangkal ke ujung; n = jumlah serat sepanjang bulu
    return np.sin((v*n-np.abs(u)*n*.16)*2*np.pi)
# satu helai bulu: abu terang supaya warnanya dikalikan warna titik
W_,H_=128,256; y,x=np.mgrid[0:H_,0:W_].astype(np.float32); u=(x+.5)/W_*2-1; v=(y+.5)/H_; s=serat(u,v,46); t=np.exp(-(u/.055)**2); a=nz(H_,W_,1.2,1.2); b=nz(H_,W_,14,10)
im=205+11*s+5*a+9*b-22*np.abs(u)**4; im=im*(1-t*.0)+38*t; celah=np.exp(-((np.abs(u)-.55-.1*b)/.02)**2)*(np.abs(((v*7+b*.3)%1)-.5)<.05); im-=60*celah; tulis('feather.jpg',np.repeat(im[...,None],3,2)*[1.,.985,.96],82); normal('feather_n.jpg',cv2.GaussianBlur(s*.8+t*7,(0,0),.7),1.1)
# perisai cuexyo 70 cm: susunan dan warnanya mengikuti gambar di Kodeks Mendoza folio 20v, digambar ulang di atas baris bulu melingkar
N_=896; y,x=np.mgrid[0:N_,0:N_].astype(np.float32); X=(x+.5)/N_*2-1; Y=1-(y+.5)/N_*2; r=np.hypot(X,Y); th=np.arctan2(X,Y)
def bidang(r,th,jr,lb):      # bulu pendek melingkar: hasil (teduh, tinggi, acak per bulu)
    k=np.floor(r/jr); n=np.maximum(np.round(2*np.pi*(k+.5)*jr/lb),4); p=(th/(2*np.pi)*n+.5*(k%2))%1; f=1-(r/jr-k); w=np.abs(p-.5)*2; tepi=np.clip((1-w**2*.9)-(1-f)*1.0+.35,0,1); id_=(k*131+np.floor((th/(2*np.pi)*n+.5*(k%2)))%n); ac=np.sin(id_*12.9898)*43758.5453; ac=ac-np.floor(ac); return np.sin((f*9-w*3.0)*2*np.pi),np.exp(-(w/.10)**2),ac,f
s,t,ac,f=bidang(r,th,.052,.040); RI=.80; xi,yi=X/RI,Y/RI; W_M,W_K,W_B,W_H,W_P=[np.array(c,np.float32) for c in((150,34,38),(214,160,46),(64,138,150),(38,84,62),(226,216,192))]
im=np.zeros((N_,N_,3),np.float32)+W_M; yb=yi-.16*xi**2+.004*np.sin(ac*6.28)      # jalur di tengah melengkung ke bawah, seperti di folio 20v
for a,b,c in((.40,.24,W_B),(.24,.185,W_P),(.185,.08,W_M),(.08,-.09,W_H),(-.09,-.34,W_K)): im[(yb<=a)&(yb>b)]=c
def sabit(cx,cy,R): u,v=X-cx*RI,Y-cy*RI; k=R*RI; a=np.hypot(u,v); lb=np.hypot(u,v-k*.20); takik=(np.abs(u)<k*.30)&(v>0); isi=(a<k)&(lb>k*.40)&~takik; g=(a<k+.016)&~isi&((a>k)|(lb>k*.40-.016))&~((np.abs(u)<k*.30-.016)&(v>0)); return isi,g      # hiasan hidung (yacametztli): cincin bercelah di atas
grs=np.zeros_like(r,bool)
for cx,cy in((0,.69),(-.47,-.52),(0,-.66),(.47,-.52)): a,b=sabit(cx,cy,.180); im[a]=W_K; grs|=b
for a in(.40,.08,-.09,-.34): grs|=np.abs(yb-a)<.010
for x0 in np.linspace(-.8,.8,9): grs|=(np.abs(xi-x0)<.006)&(yb<-.09)&(yb>-.34)
sg_=np.floor((th/(2*np.pi)+.06)*8).astype(int)%2; ci=r>RI; im[ci]=np.where((sg_==0)[...,None],W_M,W_K)[ci]; grs=(grs&(r<RI))|(np.abs(r-RI)<.010); im[grs]=(46,24,20)
im*=(1+.16*(ac-.5)+.06*s-.16*t-.18*(f<.10))[...,None]*(1+.03*nz(N_,N_,30))[...,None]; h=s*.5+t*2-f*1.5; tulis('shield.jpg',im,82); normal('shield_n.jpg',cv2.GaussianBlur(h.astype(np.float32),(0,0),1.),.9,78)
# anyaman bambu di balik perisai: bilah tegak 2 mm diikat benang mendatar
N2=512; y,x=np.mgrid[0:N2,0:N2].astype(np.float32); p=(x/N2*88)%1; i=np.floor(x/N2*88); ac=np.sin(i*12.9898)*43758.5453; ac=ac-np.floor(ac); im=np.array([176,140,88],np.float32)*(.72+.34*np.sin(p*np.pi)+.16*(ac-.5)+.03*nz(N2,N2,1,20))[...,None]; q=np.abs(((y/N2*14)%1)-.5)<.07; im[q]=(np.array([118,88,56])*(.8+.3*np.sin(p*np.pi*2))[...,None])[q]; tulis('cane.jpg',im,80)
W_,H_=256,1024; g=nz(H_,W_,1.6,70)*.5+nz(H_,W_,.7,24)*.4+nz(H_,W_,14,200)*.8; im=np.array([132,94,58],np.float32)*(1+.10*g+.05*nz(H_,W_,30))[...,None]; tulis('oak.jpg',im,80); print('tekstur',os.listdir(D))
