# tekstur buatan sendiri: kulit berbelang awan, kain tindas, anyaman topi, dan kayu perisai
import numpy as np,cv2,os
from scipy import ndimage as N
D='/home/claude/zirah/page/armours/kayan/'; os.makedirs(D,exist_ok=True); rng=np.random.default_rng(51)
nz=lambda h,w,s,sy=None:(lambda x:x/x.std())(N.gaussian_filter(rng.standard_normal((h,w)),(sy or s,s),mode='wrap')); tulis=lambda f,im,q:open(D+f,'wb').write(cv2.imencode('.jpg',im,[1,q])[1].tobytes()); simpan=lambda f,im,q=80:tulis(f,np.clip(im[...,::-1],0,255).astype(np.uint8),q)
def normal(f,h,k,q=80): gx=np.gradient(h,axis=1)*2*k; gy=np.gradient(h,axis=0)*2*k; n=np.stack([-gx,gy,np.ones_like(h)],-1); n/=np.linalg.norm(n,axis=-1,keepdims=True); tulis(f,np.clip((n*.5+.5)*255,0,255).astype(np.uint8)[...,::-1],q)
def macan(W=768,H=1536):      # awan besar: tepi hitam tebal, isi lebih gelap dari dasar, sela terang
    y,x=np.mgrid[:H,:W].astype(float); x=x+20*nz(H,W,24); y=y+26*nz(H,W,24); n=96; P=[]; tries=0
    while len(P)<n and tries<9000:
        tries+=1; p=rng.uniform([0,0],[W,H]); 
        if all(np.hypot(p[0]-q[0],(p[1]-q[1])*.72)>88 for q in P): P.append(p)
    d=np.stack([np.hypot(x-px,(y-py)*.72) for px,py in P]); d.sort(0); g=(d[1]-d[0]); g=g+4*nz(H,W,7)      # g kecil = sela antar awan
    dasar=np.array([186,152,98.]); im=np.broadcast_to(dasar,(H,W,3)).copy(); isi=np.clip((g-19)/7,0,1); tep=np.clip((g-14)/6,0,1)*(1-np.clip((g-38-9*nz(H,W,26))/16,0,1)); im=im*(1-isi[...,None]*.42)+np.array([122,88,52.])*isi[...,None]*.42; im=im*(1-tep[...,None]*.94)+np.array([24,19,17.])*tep[...,None]*.94
    tt=np.clip((nz(H,W,7,9)-1.55)/.35,0,1)*(g>44); im=im*(1-tt[...,None]*.9)+np.array([28,22,19.])*tt[...,None]*.9; im*=(1+.07*nz(H,W,1.1,6)+.05*nz(H,W,40))[...,None]; simpan('pelt.jpg',im,82)
def tindas(W=512,k=5):      # petak tindas: benjolan bantal dan jahitan
    y,x=np.mgrid[:W,:W]/W*k; fx,fy=x%1,y%1; h=(np.sin(np.pi*fx)*np.sin(np.pi*fy))**.45; j=((np.minimum(fy,1-fy)<.035)&((x*4)%1<.55))|((np.minimum(fx,1-fx)<.035)&((y*4)%1<.55)); im=np.array([214,198,160.])*(.80+.22*h)[...,None]*(1+.035*nz(W,W,30)+.02*nz(W,W,1))[...,None]; im[j]*=.86; simpan('quilt.jpg',im); normal('quilt_n.jpg',h*9-2.*j,.5)
def anyam(W=768,k=14):      # anyaman miring tiga batang
    y,x=np.mgrid[:W,:W]/W*k; a=(x+y); b=(x-y); i,j=np.floor(a),np.floor(b); atas=((i+j)%4)<2; f=np.where(atas,a%1,b%1); g3=(f*3)%1; h=np.sqrt(np.clip(np.sin(np.pi*g3),0,1))*.6+np.sin(np.pi*np.where(atas,b%1,a%1))*.5; im=np.array([176,116,54.])*(.30+.72*np.clip(h,0,1.1))[...,None]*(1+.10*nz(W,W,20)+.04*nz(W,W,2))[...,None]; simpan('cane.jpg',im); normal('cane_n.jpg',h*5,.8)
def perisai(W=512,H=1792): s=nz(H,W,2.2,60)+.6*nz(H,W,6,140); im=np.array([104,64,34.])*(1+.10*s+.08*nz(H,W,70))[...,None]; simpan('shield.jpg',im)
if __name__=='__main__': macan(); tindas(); anyam(); perisai(); print({f:os.path.getsize(D+f)//1024 for f in sorted(os.listdir(D))})
