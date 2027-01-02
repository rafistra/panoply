# tekstur buatan sendiri: lidah cawat bergaris dan muka perisai berpinggir ukir
import numpy as np,cv2,os,sys
D='/home/claude/zirah/page/armours/khmer/'; os.makedirs(D,exist_ok=True); rng=np.random.default_rng(12)
nz=lambda h,w,s,sy=None:(lambda x:x/x.std())(cv2.GaussianBlur(rng.standard_normal((h,w)).astype(np.float32),(0,0),sigmaX=s,sigmaY=sy or s)); tulis=lambda f,im,q:open(D+f,'wb').write(cv2.imencode('.jpg',im,[1,q])[1].tobytes()); simpan=lambda f,im,q=80:tulis(f,np.clip(im[...,::-1],0,255).astype(np.uint8),q)
def normal(f,h,k,q=80): gx=np.gradient(h,axis=1)*2*k; gy=np.gradient(h,axis=0)*2*k; n=np.stack([-gx,gy,np.ones_like(h)],-1); n/=np.linalg.norm(n,axis=-1,keepdims=True); tulis(f,np.clip((n*.5+.5)*255,0,255).astype(np.uint8)[...,::-1],q)
def lidah(W=256,H=1024):
    im=np.broadcast_to(np.array([180,158,120.]),(H,W,3)).copy(); y,x=np.mgrid[:H,:W]; v,u=y/H,x/W; G=(112,48,34)
    for a,b in((.04,.09),(.91,.96)): im[(u>a)&(u<b)]=G
    for a,b in((.80,.815),(.83,.87),(.885,.90),(.94,.965)): im[(v>a)&(v<b)]=G
    im*=((.86+.16*((x+y)//2%2))*(1+.05*nz(H,W,2)+.05*nz(H,W,50)))[...,None]; simpan('flap.jpg',im,80)
def perisai(W=512,H=1664):      # dasar merah tua polos, dua garis bingkai dan bunga sederhana di sepanjang tengah
    k=2; h=np.zeros((H*k,W*k),np.float32); w,l=W*k,H*k
    for d,t in((.095,8),(.135,5)): cv2.rectangle(h,(int(d*w),int(d*w*.92)),(int((1-d)*w),int(l-d*w*.92)),1.,t,cv2.LINE_AA)
    for cy,r in((.5,.17),(.27,.11),(.73,.11)):
        for i in range(8): a=i*np.pi/4; cv2.ellipse(h,((w*.5+r*w*.62*np.cos(a),l*cy+r*w*.62*np.sin(a)),(r*w*.72,r*w*.40),np.degrees(a)),1.,6,cv2.LINE_AA)
        cv2.circle(h,(w//2,int(l*cy)),int(r*w*.24),1.,-1,cv2.LINE_AA)
    h=cv2.GaussianBlur(cv2.resize(h,(W,H),interpolation=cv2.INTER_AREA),(0,0),1.); im=np.broadcast_to(np.array([104,42,30.]),(H,W,3))*(1+.07*nz(H,W,60)+.04*nz(H,W,9)+.025*nz(H,W,1.4))[...,None]; im=im*(1-h[...,None]*.75)+np.array([172,128,72.])*h[...,None]*.75; simpan('shield.jpg',im,80); normal('shield_n.jpg',h*2+.12*nz(H,W,3),.9)
if __name__=='__main__': lidah(); perisai(); print({f:os.path.getsize(D+f)//1024 for f in sorted(os.listdir(D))})
