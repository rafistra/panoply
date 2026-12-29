import sys,numpy as np,cv2; sys.path.insert(0,'/home/claude/zirah/rapi'); from base import *
def lukis2(L,az,el=.05,c=(0,.95,-.1),t=2.5,W=1000):   # L: [(v,f,warnaBGR | Nx3)]
    V=F(np.vstack([a[0] for a in L])); o=np.cumsum([0]+[len(a[0]) for a in L]); T=np.ascontiguousarray(np.vstack([a[1]+o[i] for i,a in enumerate(L)]),np.int32)
    K=np.vstack([np.broadcast_to(np.asarray(a[2],float),(len(a[1]),3)) if np.ndim(a[2])<2 else a[2][a[1]].mean(1) for a in L]); M,fw=kamera(az,el,np.array(c,float),t,W); z=np.zeros(W*W,np.float32); d=np.zeros(W*W,np.int32); C.raster(V,len(V),T,len(T),M,W,W,z,d)
    n=normalT(V,T); N=np.zeros((len(V),3)); [np.add.at(N,T[:,k],n) for k in range(3)]; N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-12; s=N[T].mean(1); s/=np.linalg.norm(s,axis=1,keepdims=True)+1e-9
    im=np.full((W*W,3),70.); ok=d>=0; q=d[ok]; s=s[q]; bl=(s@fw)<0; s=np.where(bl[:,None],-s,s); r=np.array([np.cos(az),0,-np.sin(az)]); l=fw*.55+np.array([0,.75,0])+r*(-.45); l/=np.linalg.norm(l); hh=l+fw; hh/=np.linalg.norm(hh)
    im[ok]=K[q]*(.28+.72*np.clip(s@l,0,1))[:,None]+60*(np.clip(s@hh,0,1)**24)[:,None]; return np.clip(im,0,255).astype(np.uint8).reshape(W,W,3)
if __name__=='__main__':
    B=np.load('/home/claude/zirah/bengkel/horses/badan.npz'); L=[(B['v'],B['f'],(120,150,190))]
    a=[lukis2(L,np.pi/2),lukis2(L,.8),lukis2(L,0,c=(0,.95,0)),lukis2(L,np.pi),lukis2(L,np.pi/2,c=(0,1.6,.75),t=.95),lukis2(L,.7,c=(0,1.6,.75),t=.95)]
    jejer(a,3,'/tmp/k.png')
