# tekstur buatan sendiri, mengikuti kesan warna di gambar Raffles: garis, batik, sabuk, ikat kepala
import numpy as np,cv2,os
from scipy import ndimage as N
D='/home/claude/zirah/page/armours/jawa/'; os.makedirs(D,exist_ok=True); rng=np.random.default_rng(61)
nz=lambda h,w,s,sy=None:(lambda x:x/x.std())(N.gaussian_filter(rng.standard_normal((h,w)),(sy or s,s),mode='wrap')); simpan=lambda f,im,q=82:open(D+f,'wb').write(cv2.imencode('.jpg',np.clip(im[...,::-1],0,255).astype(np.uint8),[1,q])[1].tobytes()); kain=lambda H,W:(.84+.18*((np.mgrid[:H,:W][0]//2+np.mgrid[:H,:W][1]//2)%2))*(1+.04*nz(H,W,2)+.04*nz(H,W,60))
def garis(W=512):      # empat ulangan: biru tua, hitam, dan sepasang garis putih
    x=(np.arange(W)/W*4)%1; w=np.array([[38,52,92],[20,21,28],[204,200,186]],float); i=np.select([x<.34,x<.40,x<.47,x<.51,x<.58,x<.90],[0,1,2,1,2,1],0); simpan('stripes.jpg',np.broadcast_to(w[i],(W,W,3))*kain(W,W)[...,None])
def batik(W=1024):      # garis bergerigi miring, cokelat dan hitam, di atas gading. Motif buatan sendiri, bukan motif bernama
    im=np.zeros((W,W,3),np.uint8); im[:]=(222,212,184); w=lambda p:tuple(int(round(v)) for v in p); n=9; s=W/n
    for j in range(-n,2*n):
        for k in range(n*2):
            x0=(j+.5*(k%2))*s; y0=k*s/2; p=[(x0+s*(.08+.42*t)+s*.10*np.sin(t*9+k),y0+s*(-.05+.55*t)) for t in np.linspace(0,1,9)]
            for ox in(-W,0,W):
                for oy in(-W,0,W):
                    P=[(a+ox,b+oy) for a,b in p]
                    if not any(-60<a<W+60 and -60<b<W+60 for a,b in P): continue
                    cv2.polylines(im,[np.int32(P)],False,(38,27,24),13,cv2.LINE_AA); cv2.polylines(im,[np.int32(P)],False,(126,66,34),6,cv2.LINE_AA)
                    for i,(a,b) in enumerate(P): cv2.circle(im,w((a+(-1)**i*13,b-(-1)**i*6)),6,(38,27,24) if i%2 else (126,66,34),-1,cv2.LINE_AA)
                    cv2.circle(im,w((x0+ox+s*.72,y0+oy+s*.14)),7,(126,66,34),2,cv2.LINE_AA); cv2.circle(im,w((x0+ox+s*.62,y0+oy+s*.30)),4,(38,27,24),-1,cv2.LINE_AA)
    simpan('batik.jpg',im.astype(float)*kain(W,W)[...,None],80)
def sabuk(W=256,H=512):      # u melintang, v memanjang: dasar hitam, tepi dan sulur kuning
    im=np.zeros((H,W,3),np.uint8); im[:]=(22,20,22); c=(196,150,54)
    for a in(0,int(W*.90)): im[:,a:a+int(W*.10)]=c
    y=np.arange(-20,H+20,4); P=np.stack([W/2+W*.17*np.sin(y/H*4*np.pi),y],1); cv2.polylines(im,[np.int32(P)],False,c,7,cv2.LINE_AA)
    for k in range(4):
        yc=H*(k+.5)/4; sg=1 if k%2 else -1; e=np.linspace(0,4.4,30); q=np.stack([W/2+sg*(W*.05+(34-6*e)*np.cos(e)),yc+(34-6*e)*np.sin(e)],1); cv2.polylines(im,[np.int32(q)],False,c,5,cv2.LINE_AA); cv2.circle(im,(int(W/2-sg*W*.25),int(yc)),8,c,-1,cv2.LINE_AA)
    simpan('belt.jpg',im.astype(float)*(1+.06*nz(H,W,2))[...,None])
def kepala(W=256):
    y,x=np.mgrid[:W,:W]/W; im=np.broadcast_to(np.array([172,164,156.]),(W,W,3)).copy(); m=(np.abs(((x*4)%1)-.5)<.07)|(np.abs(((y*4)%1)-.5)<.07); im[m]=(112,38,42); d=np.hypot((x*4)%1-0,(y*4)%1-0); d=np.minimum(d,np.hypot((x*4)%1-1,(y*4)%1-1)); im[d<.16]=(128,52,52); simpan('headcloth.jpg',im*kain(W,W)[...,None])
if __name__=='__main__': garis(); batik(); sabuk(); kepala(); print({f:os.path.getsize(D+f)//1024 for f in sorted(os.listdir(D))})
