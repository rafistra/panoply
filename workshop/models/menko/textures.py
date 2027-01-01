# kain hijau-biru dengan gambar pelat bergaris merah terang: satu ubin = satu pelat, ujung bulat di bawah -> assets/site/armours/menko/plates*.jpg
import numpy as np,cv2
D='/home/claude/zirah/page/armours/menko/'; n=4; W_,H=512,512; y,x=np.mgrid[0:H,0:W_].astype(np.float32); u,v=(x/W_*n)%1,(y/H*2)%1; rng=np.random.default_rng(4)
tulis=lambda f,a,q=90:open(D+f,'wb').write(cv2.imencode('.jpg',a,[1,q])[1].tobytes())
X=(u-.5)*.052; Y=(v-.5)*.104; r=.026; d=np.abs(np.where(Y>.026,np.hypot(X,Y-.026)-.0238,np.abs(X)-.0238)); d=np.where(Y>.052-.0016,np.minimum(d,np.abs(Y-.052)),d); d2=np.where(Y<-.026,np.abs(np.hypot(X,Y+.078)-.0238)+(np.abs(X)>.0238)*1.,9.); d=np.minimum(d,d2); atas=(Y<-.026)&(np.hypot(X,Y+.078)>.0238)
bisik=cv2.GaussianBlur(rng.standard_normal((H*3,W_*3)).astype(np.float32),(0,0),5)[H:2*H,W_:2*W_]; w=.0015+.00022*np.clip(bisik*12,-1.5,1.5); g=np.clip((w-d)/.0003+.5,0,1)*(.96+.04*np.clip(bisik*9,-1,1))
an=(np.sin(x/W_*2*np.pi*128)*np.sin(y/H*2*np.pi*128))*.5+.5; titik_=np.minimum(np.abs(X),9.)+0; dasar=np.array([112,122,62],np.float32); garis_=np.array([30,44,214],np.float32); c=(dasar*(1-g[...,None])+garis_*g[...,None])*(.86+.16*an+.05*np.clip(bisik*9,-1,1))[...,None]      # BGR
Hh=np.sqrt(np.clip(1-(X/.027)**2,0,1))*2.4+np.sqrt(np.clip(1-(Y/.055)**2,0,1))*1.6+an*.25; Hh=cv2.GaussianBlur(np.tile(Hh,(3,3)).astype(np.float32),(0,0),1.2)[H:2*H,W_:2*W_]*3; gx=(np.roll(Hh,-1,1)-np.roll(Hh,1,1))/2; gy=(np.roll(Hh,-1,0)-np.roll(Hh,1,0))/2; N_=np.stack([-gx,gy,np.ones_like(Hh)],-1); N_/=np.linalg.norm(N_,axis=-1,keepdims=True)
tulis('plates.jpg',np.clip(c,0,255).astype(np.uint8)); tulis('plates_n.jpg',np.clip((N_[...,::-1]*.5+.5)*255+.5,0,255).astype(np.uint8),86); print('tekstur di',D)
