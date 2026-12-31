# tekstur buatan sendiri: tenun cawat bergaris dengan bidang bermotif, pita segitiga di ujung lengan jaket, dan kayu perisai
import numpy as np,cv2,os
D='/home/claude/zirah/page/armours/nias/'; os.makedirs(D,exist_ok=True); rng=np.random.default_rng(1900)
nz=lambda h,w,sx,sy=None:(lambda x:x/x.std())(cv2.GaussianBlur(rng.standard_normal((h,w)).astype(np.float32),(0,0),sigmaX=sx,sigmaY=sy or sx))
def tulis(f,im,q=84): open(D+f,'wb').write(cv2.imencode('.jpg',np.clip(im[...,::-1],0,255).astype(np.uint8),[1,q])[1].tobytes())
MR,HT,KN,PT=[np.array(c,np.float32) for c in((122,34,30),(38,30,28),(190,140,58),(216,202,170))]
def tenun(im,k=5.): h,w=im.shape[:2]; y,x=np.mgrid[0:h,0:w]; b=((x//2+y//2)%2)*2-1; return im*(1+.045*b[...,None]+.05*nz(h,w,1,14)[...,None]*.6+.05*nz(h,w,60)[...,None])+nz(h,w,.7)[...,None]*k
# cawat: u = lebar kain, v = panjang. Garis lungsi di kedua tepi, tengahnya merah polos, bidang ketupat di dekat ujung (v besar)
W_,H_=512,1024; im=np.zeros((H_,W_,3),np.float32)+MR; x=(np.arange(W_)+.5)/W_
for a,b,c in((0,.035,HT),(.055,.075,KN),(.10,.17,HT),(.128,.142,KN),(.20,.212,PT),(.40,.415,KN),(.44,.56,HT),(.585,.60,KN),(.788,.80,PT),(.83,.90,HT),(.858,.872,KN),(.925,.945,KN),(.965,1.,HT)): im[:,(x>=a)&(x<b)]=c
yy,xx=np.mgrid[0:H_,0:W_].astype(np.float32); u=xx/W_; v=yy/H_
ket=lambda n,ph=0.:np.abs(((u*n+ph)%1)-.5)+np.abs(((v*n*2)%1)-.5)
bd=(v>.70)&(v<.955); k=ket(8); pola=np.where((k<.13)[...,None],KN,np.where(((k>.24)&(k<.31))[...,None],PT,np.where((k>.44)[...,None],MR,HT))); im[bd]=pola[bd]
for a,b,c in((.688,.697,KN),(.957,.966,KN),(.675,.682,PT)): im[(v>=a)&(v<b)]=c
tg=(u>.44)&(u<.56)&(v<.675); k2=np.abs(((v*34)%1)-.5)*2-np.abs((u-.5)/.06); im[tg&(np.abs(k2-.15)<.16)]=PT; tulis('sash.jpg',tenun(im),82)
# pita ujung lengan: segitiga kuning dan merah di atas dasar hitam; u berulang keliling, v dari tepi atas ke ujung
W_,H_=512,128; yy,xx=np.mgrid[0:H_,0:W_].astype(np.float32); u=xx/W_*4; v=yy/H_; im=np.zeros((H_,W_,3),np.float32)+HT
f=np.abs((u%1)-.5)*2; w=(v-.20)/.60; im[(w>0)&(w<1)]=MR; im[(w>0)&(w<1)&(f<w)]=KN; im[(w>.22)&(w<1)&(f<w-.34)]=HT; im[(w>0)&(w<1)&(np.abs(f-w)<.07)]=PT
for a,b,c in((.06,.13,KN),(.87,.94,KN)): im[(v>a)&(v<b)]=c
tulis('cuff.jpg',tenun(im),84)
# kayu perisai: coklat tua, serat memanjang (v)
W_,H_=384,1024; g=nz(H_,W_,2.2,90)*.5+nz(H_,W_,.8,30)*.35+nz(H_,W_,18,240)*.8; n2=nz(H_,W_,30); im=np.array([84,56,36],np.float32)*(1+.11*g+.07*n2)[...,None]; tulis('wood.jpg',im,80); print('tekstur',os.listdir(D))
