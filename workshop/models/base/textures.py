import numpy as np,cv2
def simpan(nm,H,k,alb):   # H: tinggi (baris 0 = atas), ubin berulang
    gx=(np.roll(H,-1,1)-np.roll(H,1,1))/2; gy=(np.roll(H,-1,0)-np.roll(H,1,0))/2; n=np.stack([-gx*k,gy*k,np.ones_like(H)],-1); n/=np.linalg.norm(n,axis=-1,keepdims=True)
    cv2.imwrite(f'page/textures/{nm}_n.png',np.clip((n[...,::-1]*.5+.5)*255+.5,0,255).astype(np.uint8)); cv2.imwrite(f'page/textures/{nm}_w.jpg',np.clip(alb*255,0,255).astype(np.uint8),[1,92])
T=512; y,x=np.mgrid[0:T,0:T]/T
# rantai 4-in-1: 4 kolom x 6 baris cincin per ubin
nc,nr=4,6; Z=np.full((T,T),-1.); 
for r in range(-1,nr+1):
    for c in range(-1,nc+1):
        cx=(c+.5*(r%2)+.25)/nc; cy=(r+.5)/nr; R=.150; t=.030
        dx=x-cx; dy=(y-cy)*1.0; ti=.55*(1 if r%2 else -1); d=np.sqrt(dx**2+(dy/.86)**2); q=t*t-(d-R)**2; z=np.where(q>0,np.sqrt(np.maximum(q,0))+dx*ti,-1.); Z=np.maximum(Z,z)
gap=Z<-.5; H=np.where(gap,Z[~gap].min()-.02,Z); H=cv2.GaussianBlur(np.tile(H,(3,3)).astype(np.float32),(0,0),1.0)[T:2*T,T:2*T]; a=np.clip((H-H.min())/(H.max()-H.min()),0,1)
simpan('mail',H*T,.85,(.10+1.0*a**.8)[...,None]*np.ones(3))
rng=np.random.default_rng(1); 
def der(s): n=np.tile(rng.standard_normal((T,T)).astype(np.float32),(3,3)); n=cv2.GaussianBlur(n,(0,0),s)[T:2*T,T:2*T]; return n/n.std()
weave=.5*np.sin(x*2*np.pi*64)*np.sin(y*2*np.pi*64)+.35*der(1.2)
def quilt(nm,n,dep):
    u=(x*n)%1; prof=np.sqrt(np.clip(1-(2*u-1)**2,0,1)); st=np.exp(-((np.minimum(u,1-u))/.03)**2); pk=st*(np.sin(y*2*np.pi*40)>0)
    simpan(nm,(prof*dep+weave*.55+der(9)*.8+der(28)*1.5-pk*1.5),.9,(1-.42*st-.10*(1-prof)+.03*der(1.3)+.03*der(30))[...,None]*np.ones(3))
quilt('gambeson',4,26); quilt('cloth',5,15)
simpan('steel',der(2.2)*.35+der(24)*1.2,.35,(1+.04*der(30)+.02*der(2))[...,None]*np.ones(3)*.93)

simpan('weave',np.sin(x*2*np.pi*48)*np.sin(y*2*np.pi*48)*.8+.5*der(1.4)+der(20)*1.2,.5,(1+.05*np.sin(x*2*np.pi*48)*np.sin(y*2*np.pi*48)+.03*der(1.3)+.03*der(26))[...,None]*np.ones(3)*.94)
