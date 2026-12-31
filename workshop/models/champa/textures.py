# tekstur buatan sendiri: muka perisai dengan bunga kecil tersebar, seperti di relief
import numpy as np,cv2,os
D='/home/claude/zirah/page/armours/champa/'; os.makedirs(D,exist_ok=True); rng=np.random.default_rng(21)
nz=lambda h,w,s:(lambda x:x/x.std())(cv2.GaussianBlur(rng.standard_normal((h,w)).astype(np.float32),(0,0),s)); tulis=lambda f,im,q:open(D+f,'wb').write(cv2.imencode('.jpg',im,[1,q])[1].tobytes())
def normal(f,h,k,q=80): gx=np.gradient(h,axis=1)*2*k; gy=np.gradient(h,axis=0)*2*k; n=np.stack([-gx,gy,np.ones_like(h)],-1); n/=np.linalg.norm(n,axis=-1,keepdims=True); tulis(f,np.clip((n*.5+.5)*255,0,255).astype(np.uint8)[...,::-1],q)
def perisai(W=512,HH=1664):
    k=2; h=np.zeros((HH*k,W*k),np.float32); w,l=W*k,HH*k; baris=15
    for r in range(baris):
        for c in range(3 if r%2 else 2):
            x=w*((.24+.26*c) if r%2 else (.37+.26*c)); y=l*(.075+.85*r/(baris-1)); R=w*.040; a0=rng.uniform(0,1)
            for i in range(5): a=a0+i*2*np.pi/5; cv2.ellipse(h,((x+R*.95*np.cos(a),y+R*.95*np.sin(a)),(R*1.15,R*.80),np.degrees(a)),1.,6,cv2.LINE_AA)
            cv2.circle(h,(int(x),int(y)),int(R*.32),1.,-1,cv2.LINE_AA)
    h=cv2.GaussianBlur(cv2.resize(h,(W,HH),interpolation=cv2.INTER_AREA),(0,0),1.); im=np.broadcast_to(np.array([92,56,33.]),(HH,W,3))*(1+.08*nz(HH,W,60)+.05*nz(HH,W,9)+.025*nz(HH,W,1.4))[...,None]; im=im*(1-h[...,None]*.7)+np.array([176,136,82.])*h[...,None]*.7; tulis('shield.jpg',np.clip(im[...,::-1],0,255).astype(np.uint8),80); normal('shield_n.jpg',h*2+.12*nz(HH,W,3),.9)
if __name__=='__main__': perisai(); print({f:os.path.getsize(D+f)//1024 for f in sorted(os.listdir(D))})
