# tekstur bersama zirah Jepang -> assets/site/textures/odoshi*.jpg : tali rapat (kebiki) putih di atas sisik berlak; diwarnai lewat "warna" di armour.json. 16 kepala sisik per ubin, v=0 tepi atas
import numpy as np,cv2,os
D='/home/claude/zirah/page/textures/'; W_,H=512,256; y,x=np.mgrid[0:H,0:W_].astype(np.float32); u,v=x/W_,y/H; rng=np.random.default_rng(6)
tulis=lambda f,a,q=90:open(D+f,'wb').write(cv2.imencode('.jpg',a,[1,q])[1].tobytes())
def buat(nama,batas):      # batas = sampai mana tali menutup bilah
    q=(u*32)%1; tl=np.clip((batas-v)/.02,0,1); bu=np.sqrt(np.clip(1-(2*q-1)**2,0,1)); an=np.sin((v*H/5.5+np.abs(q-.5)*1.6)*2*np.pi)*.5+.5
    s=(u*16)%1; kl=np.clip((.06-np.minimum(s,1-s))/.03,0,1); c=np.linspace(0,1,33)[:-1]; ragam=(.90+.10*rng.random(32))[np.clip((u*32).astype(int),0,31)]
    Hh=(bu*3.0+an*.7*bu)*tl+(.6*np.sqrt(np.clip(1-(2*s-1)**2,0,1))-.9*kl)*(1-tl); k=(.34+.52*bu+.14*an*bu)*ragam; col=(235*k)[...,None]*np.ones(3)*tl[...,None]+np.array([24,20,20],np.float32)*(1-.5*kl)[...,None]*(1-tl)[...,None]
    Hh=cv2.GaussianBlur(np.tile(Hh,(1,3)).astype(np.float32),(0,0),.6)[:,W_:2*W_]; gx=(np.roll(Hh,-1,1)-np.roll(Hh,1,1))/2; gy=np.gradient(Hh,axis=0); n=np.stack([-gx*.8,gy*.8,np.ones_like(Hh)],-1); n/=np.linalg.norm(n,axis=-1,keepdims=True); r=.88*tl+.24*(1-tl)
    tulis(nama+'.jpg',np.clip(col,0,255).astype(np.uint8)); tulis(nama+'_n.jpg',np.clip((n[...,::-1]*.5+.5)*255+.5,0,255).astype(np.uint8),86); tulis(nama+'_r.jpg',np.clip(np.stack([0*r,r,0*r],-1)*255,0,255).astype(np.uint8))
buat('odoshi',.80); buat('odoshi_end',.46)
print('tekstur di',D)
