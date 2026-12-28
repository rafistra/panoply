import numpy as np, cv2
O='/mnt/user-data/outputs/richard/'; Q=np.load('singa.npz'); H0,G0,A0=[Q[k].astype(np.float32) for k in 'HGA']; rng=np.random.default_rng(5)
# kaki dipendekkan supaya tiga singa muat bersusun, seperti pada stempel
_n=H0.shape[0]; _y=(np.arange(int(_n*.80))+.5); _pj=int(_n*.80); _bl=int(_n*.575); _my=np.where(_y<_bl,_y,_bl+(_y-_bl)*(_n-_bl)/(_pj-_bl)).astype(np.float32); _gx,_gy=np.meshgrid(np.arange(H0.shape[1],dtype=np.float32),_my-.5)
H0,G0,A0=[cv2.remap(a,_gx,_gy.astype(np.float32),cv2.INTER_LINEAR) for a in(H0,G0,A0)]
def d(s,sh,a=1): 
    k=max(1,int(s/4)); x=rng.standard_normal((sh[0]//k+2,sh[1]//k+2)).astype(np.float32); x=cv2.GaussianBlur(x,(0,0),s/k); x=cv2.resize(x,(sh[1],sh[0]),interpolation=cv2.INTER_CUBIC); return x/x.std()*a
def nor(h,k): h=h.astype(np.float32); gx=cv2.Sobel(h,cv2.CV_32F,1,0)*k/8; gy=cv2.Sobel(h,cv2.CV_32F,0,1)*k/8; n=np.dstack([-gx,-gy,np.ones_like(h)]); n/=np.linalg.norm(n,axis=2,keepdims=True); return n   # y ke bawah gambar, dipakai dengan flipY=false seperti tekstur lain
def simpan(nm,c,h,k,kasar,logam,q=90):
    q=min(q,86)
    cv2.imwrite(O+nm+'.jpg',np.clip(c,0,255).astype(np.uint8),[1,q]); n=nor(h,k); cv2.imwrite(O+nm+'_n.jpg',((n[...,::-1]*.5+.5)*255).clip(0,255).astype(np.uint8),[1,84]); cv2.imwrite(O+nm+'_r.jpg',cv2.resize(np.dstack([logam*255,kasar*255,np.zeros_like(kasar)]).clip(0,255).astype(np.uint8),None,fx=.6,fy=.6,interpolation=cv2.INTER_AREA),[1,82]); print(nm,c.shape)
em=np.array([70,168,226],np.float32)
def tempel(x,y,w,balik=False):   # x,y pusat piksel, w lebar piksel gambar singa penuh
    global col,h,ro,me
    hh=int(w*H0.shape[0]/H0.shape[1]); f=lambda a:cv2.resize(a[:,::-1] if balik else a,(w,hh),interpolation=cv2.INTER_AREA); Hs,Gs,As=f(H0),f(G0),f(A0); x0,y0=int(x-w/2),int(y-hh/2); s=np.s_[y0:y0+hh,x0:x0+w]; a=As[...,None]
    gd=em*(.78+.34*Hs[...,None])*(1-.82*Gs[...,None]); out=np.clip(cv2.GaussianBlur(As,(0,0),2.4)*3,0,1)[...,None]; col[s]=(col[s]*(1-.62*out)+np.array([20,14,40])*.62*out)*(1-a)+gd*a; h[s]=h[s]*(1-As)+(.55+1.0*Hs)*As; ro[s]=ro[s]*(1-As)+(.30+.45*Gs)*As; me[s]=me[s]*(1-As)+(1-Gs*.9)*As
# ---- perisai: 0.54 x 0.84 m
W,Ht=840,1306; col=np.zeros((Ht,W,3),np.float32); h=np.zeros((Ht,W),np.float32); ro=np.full((Ht,W),.52,np.float32); me=np.zeros((Ht,W),np.float32); mm=W/.54
col[:]=np.array([40,30,168]); col*=(1+d(70,(Ht,W),.05)+d(7,(Ht,W),.025)+d(1.3,(Ht,W),.02))[...,None]; h+=d(1.6,(Ht,W),.018)
for y,w in((.178,.400),(.404,.352),(.598,.248)): tempel(W/2,y*mm,int(w*mm))
g=np.zeros((Ht,W),np.uint8)
for _ in range(26): a=(rng.uniform(0,W),rng.uniform(0,Ht*.8)); an=rng.normal(.9,.5); l=rng.uniform(15,95); cv2.line(g,(int(a[0]),int(a[1])),(int(a[0]+l*np.cos(an)),int(a[1]+l*np.sin(an))),int(rng.uniform(50,150)),1,cv2.LINE_AA)
m=g/255.; col=col*(1-m[...,None])+np.array([120,150,175])*m[...,None]; h-=m*.25; simpan('perisai',col,h,9,ro,me,91)
# ---- pelat singa jambul, dipakai kedua sisi: 0.24 x 0.12 m
W,Ht=1024,512; col=np.zeros((Ht,W,3),np.float32); h=np.zeros((Ht,W),np.float32); ro=np.full((Ht,W),.34,np.float32); me=np.zeros((Ht,W),np.float32); col[:]=np.array([36,24,150]); col*=(1+d(60,(Ht,W),.05)+d(3,(Ht,W),.02))[...,None]; tempel(W*.5,Ht*.56,560); simpan('jambul',col,h,9,ro,me,91)
# ---- mantel: ubin 0.36 m, sabit perak dan matahari berselang
S=1024; col=np.zeros((S,S,3),np.float32); X,Y=np.meshgrid(np.arange(S),np.arange(S)); tw=.5+.5*np.sin((X+Y)*2*np.pi/6.4); wf=.5+.5*np.sin((X-Y)*2*np.pi/64); col[:]=np.array([112,46,26]); col*=(.90+.16*tw+.0*wf)[...,None]; col*=(1+d(3,(S,S),.03))[...,None]; h=.10*tw; ro=np.full((S,S),.62,np.float32); me=np.zeros((S,S),np.float32)
def pasang(mask,hh,warna=(214,212,206)):
    global col,h,ro,me
    m=np.clip(mask,0,1); sh=np.clip(cv2.GaussianBlur(m,(0,0),5)*1.5,0,1)[...,None]; col=col*(1-.45*sh); col=col*(1-m[...,None])+np.array(warna,np.float32)*(.62+.42*hh)[...,None]*m[...,None]; h=h*(1-m)+(1.0+1.5*hh)*m; ro=ro*(1-m)+.30*m; me=me*(1-m)+m
N=4; P=S/N
for i in range(N):
    for j in range(N):
        cx,cy=(j+.5)*P,(i+.5)*P; dx=(X-cx+S/2)%S-S/2; dy=(Y-cy+S/2)%S-S/2; r=np.hypot(dx,dy); th=np.arctan2(dy,dx)
        if (i+j)%2==0: R=60.; r2=np.hypot(dx,dy+26); a=np.minimum(R-r,r2-49.); pasang(a/1.6,np.clip(a/14,0,1)**.5)
        else:
            a=38-r; pasang(a/1.6,np.clip(1-(r/38)**2,0,1)**.5)
            k=np.abs(((th*8/np.pi)+1)%2-1); pj=np.where((np.floor(th*8/np.pi+1)%2)>0,64,64); a=(pj-r)*.16-(1-k)*0-r*(k*.16); a=np.where(r>40,np.minimum((62-r)*.30,(1-k*1.9)*r*.12),-1); pasang(a/1.4,np.clip(a/6,0,1)**.5)
simpan('mantel',col,h,2.6,ro,me,90)
# ---- samit merah mawar: ubin 0.24 m, bulatan samar bertenun
S=768; X,Y=np.meshgrid(np.arange(S),np.arange(S)); col=np.zeros((S,S,3),np.float32); tw=.5+.5*np.sin((X*1.+Y*.5)*2*np.pi/6); pt=np.zeros((S,S),np.float32); P=S/3
for i in range(3):
    for j in range(3):
        for ox,oy,R in((.5,.5,.40),(0,0,.12)):
            cx,cy=(j+ox)*P,(i+oy)*P; dx=(X-cx+S/2)%S-S/2; dy=(Y-cy+S/2)%S-S/2; r=np.hypot(dx,dy)/P; th=np.arctan2(dy,dx); q=np.clip((.016-np.abs(r-R))/.006,0,1); pt=np.maximum(pt,q)
            if R>.2: pt=np.maximum(pt,np.clip((.013-np.abs(r-.33))/.006,0,1)); pt=np.maximum(pt,np.clip((.22*np.abs(np.cos(2*th))**1.5+.03-r)/.012,0,1)*.85); b=.012-np.hypot((r-.365),(((th*20/np.pi)%1)-.5)*.115); pt=np.maximum(pt,np.clip(b/.004,0,1))
pt=cv2.GaussianBlur(pt,(0,0),1.); base=np.array([70,44,158],np.float32); col=base*(.88+.12*tw)[...,None]*(1-pt[...,None])+np.array([98,72,190],np.float32)*(.92+.10*tw)[...,None]*pt[...,None]; col*=(1+d(40,(S,S),.02))[...,None]; simpan('samit',col,.12*tw+.5*pt,1.6,.62-.20*pt,np.zeros((S,S),np.float32),90)
# ---- sisik perak sarung: ubin 0.06 x 0.06 m
S=512; X,Y=np.meshgrid(np.arange(S),np.arange(S)); h=np.zeros((S,S),np.float32); e=np.zeros((S,S),np.float32); P=S/8
for row in range(16):   # baris atas menindih baris bawah
    cy=(15-row)*P/1.0/2*2/2*1.0; cy=(15-row)*S/16; ox=.5 if row%2 else 0.; 
    dx=((X/P+ox)%1-.5)*P; dy=(Y-cy+S*.5)%S-S*.5; r=np.hypot(dx,np.maximum(dy,0)*1.0); a=np.where((dy>-P*.2)&((Y<S*.75)|(row!=15)),P*.56-r,-9); m=a>0; hh=.35+.65*np.clip(1-(r/(P*.56))**3,0,1)-.004*0; h=np.where(m,hh+.012*row*0,h); e=np.where(m,np.clip(1-a/3.2,0,1),e)
h=cv2.GaussianBlur(h,(0,0),1.); col=np.zeros((S,S,3),np.float32); col[:]=np.array([205,204,200]); col*=(.55+.5*h)[...,None]*(1-.6*e[...,None]); simpan('sisik',col,h,5,.30+.35*e,1-.4*e,90)
import glob
I=[cv2.resize(cv2.imread(O+n+'.jpg'),(420,420 if n!='perisai' else 653)) for n in('perisai','jambul','mantel','samit','sisik')]; c=np.zeros((653,2100,3),np.uint8)
for i,m in enumerate(I): c[:m.shape[0],i*420:i*420+420]=m
cv2.imwrite('/tmp/tx.png',c)
