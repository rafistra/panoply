# tekstur buatan sendiri: lilitan kaki bermotif duri ikan, papan kayu, gagang tombak, muka perisai
import numpy as np,cv2,os,sys
D='/home/claude/zirah/page/paket/norman/'; os.makedirs(D,exist_ok=True); rng=np.random.default_rng(11)
nz=lambda h,w,s:(lambda x:x/x.std())(cv2.GaussianBlur(rng.standard_normal((h,w)).astype(np.float32),(0,0),s))
def lilit():   # u sepanjang pita (ubin 6 cm), v lebar pita 7 cm
    W,H=512,512; yy,xx=np.mgrid[0:H,0:W].astype(np.float32); z=(yy/H*8)%2; tri=np.where(z<1,z,2-z); ph=(xx/W*16+tri*3.2)%1; b=np.sqrt(np.clip(1-(2*ph-1)**2,0,1)); benang=.5+.5*np.sin(yy/H*2*np.pi*64); h=b*.8+benang*.2
    im=np.array([108,64,50],np.float32)*(.62+.42*b[...,None]); im2=np.array([132,88,68],np.float32)*(.62+.42*b[...,None]); m=((ph*1.)<.5)[...,None]; im=np.where(m,im,im2); im*=(1+.05*nz(H,W,1.))[...,None]
    e=np.minimum(yy,H-1-yy)/H; tp=(e<.045)[...,None]; im=np.where(tp,np.array([150,120,76],np.float32)*(.8+.2*np.sin(xx/W*2*np.pi*40))[...,None],im)
    cv2.imwrite(D+'lilit.jpg',np.clip(im[...,::-1],0,255).astype(np.uint8),[1,90]); gx=(np.roll(h,-1,1)-np.roll(h,1,1))*2.2; gy=(np.roll(h,-1,0)-np.roll(h,1,0))*2.2; n=np.stack([-gx,-gy,np.ones_like(h)],-1); n/=np.linalg.norm(n,axis=-1,keepdims=True); cv2.imwrite(D+'lilit_n.jpg',((n*.5+.5)*255).astype(np.uint8)[...,::-1],[1,88])
def kayu(f,dasar,gelap,W,H,n,papan=0):
    x=np.linspace(0,1,W)[None]; hal=cv2.GaussianBlur(rng.standard_normal((H,W)).astype(np.float32),(0,0),sigmaX=1.1,sigmaY=30); hal/=hal.std(); wv=cv2.GaussianBlur(rng.standard_normal((H,W)).astype(np.float32),(0,0),sigmaX=20,sigmaY=120); wv/=wv.std(); s=.5+.5*np.sin((x*n+wv*.4)*2*np.pi); t=np.clip(.30*s**2+.11*hal+.10*wv+.25,0,1)[...,None]; im=np.array(dasar)*(1-t)+np.array(gelap)*t
    if papan:
        for i in range(papan): a,b=int(i*W/papan),int((i+1)*W/papan); im[:,a:b]*=1+rng.uniform(-.10,.10); im[:,max(a-1,0):a+2]*=.42
    cv2.imwrite(f,np.clip(im[...,::-1],0,255).astype(np.uint8),[1,90])
if __name__=='__main__': lilit(); kayu(D+'kayu.jpg',(190,150,100),(128,88,52),256,1024,5); kayu(D+'papan.jpg',(176,138,92),(112,78,46),640,1024,14,8)
