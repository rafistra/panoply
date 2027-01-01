# melukis tekstur dua dimensi: bidang berwarna (RGB 0..255), garis, bunga, awan, sulur, lempeng. Dijalankan dengan exec dari textures.py tiap paket; DEST = folder tujuan
import cv2,numpy as np,os
F4=np.float32
def nz(H,W,s,seed=1): n=cv2.GaussianBlur(np.tile(np.random.default_rng(seed).standard_normal((H,W)).astype(F4),(3,3)),(0,0),s)[H:2*H,W:2*W]; return n/n.std()
class Bidang:
    """kanvas W x H; semua koordinat dalam pecahan u 0..1, v 0..1 (v 0 = atas), lebar garis dalam pecahan lebar. rel = tinggi untuk peta normal"""
    def __init__(s,W,H,warna,ss_=2): s.W,s.H,s.k=W,H,ss_; s.im=np.broadcast_to(np.array(warna,F4),(H,W,3)).copy(); s.rel=np.zeros((H,W),F4); y,x=np.mgrid[0:H,0:W].astype(F4); s.u,s.v=(x+.5)/W,(y+.5)/H
    def tutup(s,m,warna,a=1.,naik=0.): m=np.clip(m,0,1).astype(F4); s.im=s.im*(1-a*m[...,None])+np.array(warna,F4)*(a*m[...,None]); s.rel+=naik*m; return s
    def topeng(s,lukis): m=np.zeros((s.H*s.k,s.W*s.k),np.uint8); lukis(m,lambda p:np.round(np.asarray(p,float)*[s.W*s.k*16,s.H*s.k*16]).astype(np.int32).reshape(-1,1,2)); return cv2.resize(m,(s.W,s.H),interpolation=cv2.INTER_AREA).astype(F4)/255
    def isi(s,P_,warna,a=1.,naik=0.): L=P_ if isinstance(P_,list) else [P_]; return s.tutup(s.topeng(lambda m,f:[cv2.fillPoly(m,[f(p)],255,cv2.LINE_AA,4) for p in L]),warna,a,naik)
    def garis(s,P_,lebar,warna,tutup=False,a=1.,naik=0.): L=P_ if isinstance(P_,list) else [P_]; w=max(1,int(round(lebar*s.W*s.k))); return s.tutup(s.topeng(lambda m,f:[cv2.polylines(m,[f(p)],tutup,255,w,cv2.LINE_AA,4) for p in L]),warna,a,naik)
    def bintik(s,C,r,warna,a=1.,naik=0.): t=np.linspace(0,2*np.pi,20)[:-1]; return s.isi([np.stack([c[0]+r*np.cos(t),c[1]+r*s.W/s.H*np.sin(t)],1) for c in C],warna,a,naik)
    def derau(s,a=.05,seed=3): s.im*=(1+a*(.5*nz(s.H,s.W,40,seed)+.35*nz(s.H,s.W,1.2,seed+1)+.3*nz(s.H,s.W,6,seed+2)))[...,None]; return s
    def simpan(s,nama,q=84,normal=0.,orm=None):
        t=lambda f,a:open(os.path.join(DEST,f),'wb').write(cv2.imencode('.jpg',np.clip(a,0,255).astype(np.uint8),[1,q])[1].tobytes()); t(nama+'.jpg',s.im[...,::-1])
        if normal: h=cv2.GaussianBlur(s.rel,(0,0),.9); n=np.dstack([-cv2.Sobel(h,cv2.CV_32F,1,0,ksize=3)*normal,cv2.Sobel(h,cv2.CV_32F,0,1,ksize=3)*normal,np.ones_like(h)]); n/=np.linalg.norm(n,axis=2,keepdims=True); t(nama+'_n.jpg',(n[...,::-1]*.5+.5)*255+.5)
        if orm is not None: m,r=orm; t(nama+'_r.jpg',np.dstack([m+0*s.u,r+0*s.u,0*s.u])*255)
def putar2(P_,a): c,s=np.cos(a),np.sin(a); return np.asarray(P_)@np.array([[c,s],[-s,c]])
def bunga(b,c,r,kelopak,tengah,n=8,putar_=0.,tepi=None,naik=0.):      # bunga berkelopak n; r pecahan lebar
    A=np.array([1,b.W/b.H]); t=np.linspace(0,2*np.pi,24)[:-1]; L=[np.array(c)+putar2(np.stack([.60*r+.40*r*np.cos(t),(.30*r*(8/n)**.7)*np.sin(t)],1),putar_+2*np.pi*i/n)*A for i in range(n)]
    if tepi is not None: b.isi([np.array(c)+(p-np.array(c))*1.16 for p in L],tepi)
    b.isi(L,kelopak,naik=naik); b.bintik([c],r*.27,tengah,naik=naik)
def awan(b,c,r,warna,lebar,putar_=0.,balik=1,a=1.,naik=0.):      # awan berekor: tiga ikal dan ekor
    A=np.array([1,b.W/b.H]); L=[]
    for x,y,s,d in((-.45,.05,.42,1),(.38,.02,.42,-1),(0,-.38,.46,1)): t=np.linspace(0,1,30); w=.5*np.pi+d*t*3.4*np.pi/1.6; q=s*(1-.78*t); L.append(np.stack([x+q*np.cos(w),y+q*np.sin(w)],1))
    t=np.linspace(0,1,24); L.append(np.stack([-.1+1.5*t,.48+.22*np.sin(t*np.pi*1.6)],1)); b.garis([np.array(c)+putar2(p*[balik,1],putar_)*r*A for p in L],lebar,warna,a=a,naik=naik)
def sulur(b,c,r,warna,lebar,putar_=0.,d=1,putaran=1.4,daun=True,a=1.,naik=0.):      # batang berulir dengan daun kecil
    A=np.array([1,b.W/b.H]); t=np.linspace(0,1,48); w=putar_+d*t*putaran*2*np.pi; q=r*(1-.85*t); P_=np.stack([q*np.cos(w),q*np.sin(w)],1); b.garis([np.array(c)+P_*A],lebar,warna,a=a,naik=naik)
    if daun:
        L=[]
        for i in range(5,42,6): p=P_[i]; e=p/np.hypot(*p); s_=r*.22*(1-.6*t[i]); g=np.stack([np.array([0,.5,1,.5]),np.array([0,.26,0,-.26])],1)*s_; L.append(np.array(c)+(p+putar2(g,np.arctan2(e[1],e[0])+d*.6))*A)
        b.isi(L,warna,a,naik)
