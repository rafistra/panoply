# tekstur prosedural: sane = 8 kepala sisik kiritsuke per ubin, di atasnya lubang tali; v=0 tepi atas bilah
import numpy as np,cv2,os,sys
from toolkit import AKAR
D=os.path.join(os.environ.get('TEKSTUR','assets/site/armours/tadakatsu'),''); os.makedirs(D,exist_ok=True); rng=np.random.default_rng(5); W,H=512,256; y,x=np.mgrid[0:H,0:W].astype(np.float32); u,v=x/W,y/H
def der(s): n=np.tile(rng.standard_normal((H,W)).astype(np.float32),(3,3)); n=cv2.GaussianBlur(n,(0,0),s)[H:2*H,W:2*W]; return n/n.std()
q=(u*8)%1; ktop=.020+.060*np.abs(q-.42)**1.4*2.2; celah=np.clip((.055-np.minimum(q,1-q))/.03,0,1)*np.clip((.30-v)/.04,0,1); kepala=np.clip((v-ktop)/.018,0,1); Hh=2.6*kepala*(1-celah)+.55*np.sqrt(np.clip(1-(2*q-1)**2,0,1))*np.clip((.9-v)/.2,0,1)
Hh=cv2.GaussianBlur(np.tile(Hh,(1,3)),(0,0),1.1)[:,W:2*W]; r=.24+.10*(1-kepala)+.35*celah; col=np.full((H,W,3),(19,16,15),np.float32)*(1-.55*celah*1.)[...,None]*(.45+.55*kepala)[...,None]
for cy in(.17,.36):
    for i in range(16):
        m=np.zeros((H,W),np.float32); cv2.circle(m,(int((i+.5)*W/16),int(cy*H)),4,1.,-1,cv2.LINE_AA); col*=(1-.75*m)[...,None]; Hh-=1.6*m; r=np.maximum(r,.7*m)
Hh+=.10*der(5); r=np.clip(r+.02*der(4),.1,1); gx=(np.roll(Hh,-1,1)-np.roll(Hh,1,1))/2; gy=np.gradient(Hh,axis=0); n=np.stack([-gx*.8,gy*.8,np.ones_like(Hh)],-1); n/=np.linalg.norm(n,axis=-1,keepdims=True)
tulis=lambda f,a,o=[]:open(D+f,'wb').write(cv2.imencode(f[f.rindex('.'):],a,o)[1].tobytes())
tulis('sane.jpg',np.clip(col,0,255).astype(np.uint8),[1,92]); tulis('sane_n.jpg',np.clip((n[...,::-1]*.5+.5)*255+.5,0,255).astype(np.uint8),[1,90]); tulis('sane_r.jpg',np.clip(np.stack([0*r,r,0*r],-1)*255,0,255).astype(np.uint8),[1,92]); print('tekstur di',D)
# kebiki: tali hitam tegak yang rapat di 74% atas bilah, lak polos di bawahnya; 8 pasang per ubin
q=(u*16)%1; tl=np.clip((.76-v)/.02,0,1); bu=np.sqrt(np.clip(1-(2*q-1)**2,0,1)); an=np.sin((v*H/5.5+np.abs(q-.5)*1.6)*2*np.pi)*.5+.5; Hh=(bu*3.0+an*.6*bu)*tl; col=(np.array([34,30,30],np.float32)*(.45+.55*bu+.18*an*bu)[...,None])*tl[...,None]+np.array([19,16,15],np.float32)*(1-tl)[...,None]; r=.86*tl+.22*(1-tl)
gx=(np.roll(Hh,-1,1)-np.roll(Hh,1,1))/2; gy=np.gradient(Hh,axis=0); n=np.stack([-gx*.8,gy*.8,np.ones_like(Hh)],-1); n/=np.linalg.norm(n,axis=-1,keepdims=True)
tulis('kebiki.jpg',np.clip(col,0,255).astype(np.uint8),[1,92]); tulis('kebiki_n.jpg',np.clip((n[...,::-1]*.5+.5)*255+.5,0,255).astype(np.uint8),[1,88]); tulis('kebiki_r.jpg',np.clip(np.stack([0*r,r,0*r],-1)*255,0,255).astype(np.uint8),[1,92])
# raden: serpih kerang mutiara di lak hitam, untuk gagang tombak
col=np.full((H,W,3),(17,14,13),np.float32); r=np.full((H,W),.20,np.float32)
for _ in range(330):
    c=rng.uniform(0,W),rng.uniform(0,H); a=rng.uniform(0,6.3); l=rng.uniform(3,9); p=np.array([[c[0]+l*np.cos(a+k)*s,c[1]+l*np.sin(a+k)*s] for k,s in((0,1),(1.6,.55),(3.1,.8),(4.6,.5))],np.int32); w_=np.array([(190,196,170),(176,190,196),(196,176,190)][rng.integers(3)],float)*rng.uniform(.45,.95)
    for dx in(-W,0,W): cv2.fillPoly(col,[p+[dx,0]],w_.tolist(),cv2.LINE_AA)
tulis('raden.jpg',np.clip(col,0,255).astype(np.uint8),[1,90])
