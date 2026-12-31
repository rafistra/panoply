# tekstur buatan sendiri: kulit zirah, sabuk rotan, pita manik, dan ujung cawat
import numpy as np,cv2,os
from scipy import ndimage as N
D='/home/claude/zirah/page/armours/alor/'; os.makedirs(D,exist_ok=True); rng=np.random.default_rng(41)
nz=lambda h,w,s,sy=None:(lambda x:x/x.std())(N.gaussian_filter(rng.standard_normal((h,w)),(sy or s,s),mode='wrap')); tulis=lambda f,im,q:open(D+f,'wb').write(cv2.imencode('.jpg',im,[1,q])[1].tobytes()); simpan=lambda f,im,q=80:tulis(f,np.clip(im[...,::-1],0,255).astype(np.uint8),q)
def normal(f,h,k,q=80): gx=np.gradient(h,axis=1)*2*k; gy=np.gradient(h,axis=0)*2*k; n=np.stack([-gx,gy,np.ones_like(h)],-1); n/=np.linalg.norm(n,axis=-1,keepdims=True); tulis(f,np.clip((n*.5+.5)*255,0,255).astype(np.uint8)[...,::-1],q)
def kulit(W=1024):      # cokelat kekuningan, berbercak dan bergores
    a=nz(W,W,50); b=nz(W,W,14); c=nz(W,W,26,9); im=np.array([164,126,78.])*(1+.09*a+.07*b+.03*nz(W,W,1.2))[...,None]; k=np.clip((c-1.25)/.5,0,1)[...,None]*.55; im=im*(1-k)+np.array([88,58,34.])*k; k=np.clip((a*.7+b*.5-1.1)/.8,0,1)[...,None]*.4; im=im*(1-k)+np.array([118,82,46.])*k; h=.4*b+.25*nz(W,W,3); g=np.zeros((W,W),np.float32)
    for _ in range(70): x,y=rng.uniform(0,W,2); t=rng.uniform(0,np.pi); l=rng.uniform(20,130); cv2.line(g,(int(x),int(y)),(int(x+l*np.cos(t)),int(y+l*np.sin(t))),float(rng.uniform(.3,1)),1,cv2.LINE_AA)
    simpan('hide.jpg',im*(1-.22*g[...,None])); normal('hide_n.jpg',h-1.2*g,.5)
def sabuk(W=1024,H=512):      # anyaman silang rotan, jalur merah di tengah dengan kait kuningan berkelok
    y,x=np.mgrid[:H,:W].astype(float); k=16; i,j=np.floor(x/k),np.floor(y/k); atas=((i+j)%4)<2; fx,fy=x/k-i,y/k-j; h=np.where(atas,np.sin(np.pi*fy)**.5,np.sin(np.pi*fx)**.5); im=np.array([150,98,46.])*(.40+.70*h[...,None])*np.where(atas,1.06,.90)[...,None]*(1+.08*nz(H,W,12))[...,None]; v=y/H; m=(np.abs(v-.5)<.13); im[m]=(np.array([128,34,32.])*(1+.10*nz(H,W,2))[...,None])[m]; h[m]=1.; z=np.abs(v-(.5+.075*(2*np.abs((x/64)%1-.5)*2-1)))<.012; im[z]=(196,160,84); h=h+z*.8
    for a in(.03,.97,.355,.645): b=np.abs(v-a)<.016; im[b]=(np.array([176,124,62.])*(.8+.3*np.abs(np.sin(x*np.pi/14)))[...,None])[b]; h[b]=1.3
    simpan('belt.jpg',im); normal('belt_n.jpg',cv2.GaussianBlur(h.astype(np.float32),(0,0),1.)*3,.8)
def pita(W=256,H=256):      # manik kecil, pola berkelok merah, putih, hitam
    y,x=np.mgrid[:H,:W]; n=26; i,j=(x*n//W),(y*n//H); z=(j+np.abs(i%13-6))%13; im=np.where((z<5)[...,None],(126,32,30),np.where((z<7)[...,None],(206,198,178),(24,21,22))).astype(float); f=np.hypot((x*n/W)%1-.5,(y*n/H)%1-.5); im*=(.30+.80*np.clip(1.25-f*1.7,0,1))[...,None]; b=(y<9)|(y>H-10); im[b]=(120,84,50); simpan('headband.jpg',im,84)
def lidah(W=512,H=1024):
    y,x=np.mgrid[:H,:W]; u=x/W; im=np.broadcast_to(np.array([108,80,54.]),(H,W,3)).copy()
    for a,b,c in((.02,.06,(52,60,92)),(.09,.11,(196,184,156)),(.14,.24,(62,40,30)),(.27,.29,(196,184,156)),(.31,.36,(84,50,78)),(.40,.42,(196,184,156)),(.46,.54,(62,40,30))):
        for p,q in((a,b),(1-b,1-a)): im[(u>=p)&(u<q)]=c
    im*=((.84+.18*((x//2+y//2)%2))*(1+.05*nz(H,W,2)+.05*nz(H,W,60)))[...,None]; simpan('flap.jpg',im,80)
if __name__=='__main__': kulit(); sabuk(); pita(); lidah(); print({f:os.path.getsize(D+f)//1024 for f in sorted(os.listdir(D))})
