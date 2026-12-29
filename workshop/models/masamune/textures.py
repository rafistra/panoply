import numpy as np,cv2
D='/home/claude/zirah/page/armours/masamune/'; rng=np.random.default_rng(5); W,H=256,256; y,x=np.mgrid[0:H,0:W].astype(np.float32); u,v=x/W,y/H
def der(s): n=np.tile(rng.standard_normal((H,W)).astype(np.float32),(3,3)); n=cv2.GaussianBlur(n,(0,0),s)[H:2*H,W:2*W]; return n/n.std()
# satu ubin = satu lajur ikada: empat bilah tegak bersusun, jahitan silang di dua tempat, tepi lajur dari kain
q=(u*4)%1; bil=np.sqrt(np.clip(1-(2*q-1)**2*1.05,0,1)); tepi=(v>.93)|(v<.02); Hh=bil*3.2; col=np.full((H,W,3),(18,15,14),np.float32); col[bil<.12]=(7,6,6); r=np.full((H,W),.22,np.float32); r[bil<.12]=.8
Hh=np.where(tepi,0,Hh); r=np.where(tepi,.6,r)
for cy in(.30,.72):
    m=np.zeros((H,W),np.uint8); cx,cy_=W//2,int(cy*H); d=15
    for s in(-1,1): cv2.line(m,(cx-d,cy_-s*d),(cx+d,cy_+s*d),255,9,cv2.LINE_AA)
    m=(m/255.)[...,None]; col=col*(1-m)+np.array([52,146,172],np.float32)*m; Hh=Hh*(1-m[...,0])+5*m[...,0]; r=r*(1-m[...,0])+.85*m[...,0]
col*=(1+.05*der(3))[...,None]; gx=(np.roll(Hh,-1,1)-np.roll(Hh,1,1))/2; gy=np.gradient(Hh,axis=0); n=np.stack([-gx*.9,gy*.9,np.ones_like(Hh)],-1); n/=np.linalg.norm(n,axis=-1,keepdims=True)
cv2.imwrite(D+'ikada.jpg',np.clip(col,0,255).astype(np.uint8),[1,92]); cv2.imwrite(D+'ikada_n.png',np.clip((n[...,::-1]*.5+.5)*255+.5,0,255).astype(np.uint8)); cv2.imwrite(D+'ikada_r.jpg',np.clip(np.stack([0*r,r,0*r],-1)*255,0,255).astype(np.uint8),[1,92])
