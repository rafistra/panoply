# tekstur buatan sendiri: kulit macan tutul, kuningan berpola sisik, dan dua lambang dada
import numpy as np,cv2,os
D='/home/claude/zirah/page/armours/husar/'; os.makedirs(D,exist_ok=True); rng=np.random.default_rng(1640)
nz=lambda h,w,sx,sy=None:(lambda x:x/x.std())(cv2.GaussianBlur(rng.standard_normal((h,w)).astype(np.float32),(0,0),sigmaX=sx,sigmaY=sy or sx))
def tulis(f,im,q=84): open(D+f,'wb').write(cv2.imencode('.jpg',np.clip(im[...,::-1],0,255).astype(np.uint8),[1,q])[1].tobytes())
def normal(f,h,k,q=82): gx=(np.roll(h,-1,1)-np.roll(h,1,1))*k; gy=(np.roll(h,-1,0)-np.roll(h,1,0))*k; n=np.stack([-gx,gy,np.ones_like(h)],-1); n/=np.linalg.norm(n,axis=-1,keepdims=True); tulis(f,(n*.5+.5)*255,q)
# ---------------- macan tutul: 64 x 80 cm, tengah punggung di x=.5 ----------------
W,H=820,1024; S=W/.64; yy,xx=np.mgrid[0:H,0:W].astype(np.float32); X=np.abs(xx/W-.5)*.64
t=np.clip((X-.04)/.20,0,1)[...,None]; im=np.array([190,132,66.])*(1-t)+np.array([222,190,140.])*t
m1=np.zeros((H,W),np.float32); m2=np.zeros((H,W),np.float32); tk=[]
def bercak(mm,c,r,a,g,n=11): th=np.linspace(0,2*np.pi,n)[:-1]; rr=r*(1+.24*rng.standard_normal(n-1)); P=np.stack([c[0]+rr*np.cos(th)*g*np.cos(a)-rr*np.sin(th)*np.sin(a),c[1]+rr*np.cos(th)*g*np.sin(a)+rr*np.sin(th)*np.cos(a)],1); cv2.fillPoly(mm,[np.round(P*16).astype(np.int32)],1.,cv2.LINE_AA,4)
for _ in range(9000):
    p=rng.random(2)*[W,H]; x=abs(p[0]/W-.5)*.64; d=.034 if x<.20 else .026
    if all(np.hypot(*(p-q[:2]))>d*S*(1 if q[2]>.03 else .92) for q in tk): tk.append((p[0],p[1],d))
for x,y,d in tk:
    r=d*S*.36; besar=d>.03; k=rng.integers(3,6) if besar else 1
    if besar:
        bercak(m2,(x,y),r*.80,0,1.); a0=rng.random()*6.28
        for i in range(k): a=a0+i*2*np.pi/k+rng.normal(0,.12); bercak(m1,(x+np.cos(a)*r*.86,y+np.sin(a)*r*.92),r*.36,a+np.pi/2,1.7)
    else: bercak(m1,(x,y),r*.72,rng.random()*3,1.35)
bulu=nz(H,W,.8,6.); m1=cv2.GaussianBlur(np.roll(m1,0),(0,0),1.); gs=np.clip(m1+.10*bulu*(m1>.05)*(m1<.95),0,1)[...,None]; m2=cv2.GaussianBlur(m2,(0,0),3.)[...,None]
im=im*(1-m2*.30)+np.array([128,72,28.])*m2*.30; im=im*(1-gs)+np.array([34,22,16.])*gs; im*=(1+.085*bulu+.05*nz(H,W,40))[...,None]; tulis('leopard.jpg',im,80); normal('leopard_n.jpg',cv2.GaussianBlur(bulu,(0,0),.7),.35,70)
# ---------------- kuningan berpola sisik dipukul: 4 x 4 cm, berulang ----------------
N_=256; yy,xx=np.mgrid[0:N_,0:N_].astype(np.float32)/N_; h=np.zeros((N_,N_),np.float32); n=8
for i in range(-1,2*n+1):
    o=.5*(i%2); u=(xx*n+o)%1-.5; v=yy*n-i*.5; r=np.hypot(u,v); k=(r<.56)&(v>=0); h=np.where(k,.25+.75*np.clip(np.cos(np.clip(r/.56,0,1)*np.pi/2),0,1)**.7,h)
g=np.array([222,176,92.])*(.42+.58*np.clip(h,0,1))[...,None]*(1+.03*nz(N_,N_,1.2))[...,None]; tulis('brass.jpg',g,82); normal('brass_n.jpg',cv2.GaussianBlur(h,(0,0),1.),2.6,82)
# ---------------- lambang: kiri salib ksatria, kanan Maria dalam sinar ----------------
M=512; yy,xx=np.mgrid[0:M,0:M].astype(np.float32); x=(xx/M-.5)*2; y=-(yy/M-.5)*2; r=np.hypot(x,y); th=np.arctan2(y,x)
def cincin(h):      # tepi bermutiara
    for i in range(44): a=i*2*np.pi/44; d=np.hypot(x-.905*np.cos(a),y-.905*np.sin(a)); h=np.maximum(h,np.where(d<.062,.5+.5*np.sqrt(np.clip(1-(d/.062)**2,0,1)),0))
    return h
h1=np.where(r<.84,.30,.18)+.10*np.exp(-((r-.80)/.03)**2); ov=np.full((M,M),9.,np.float32)
for i in range(4): a=np.pi/4*0+i*np.pi/2; c=np.array([np.cos(a),np.sin(a)])*.47; dx,dy=x-c[0],y-c[1]; p=dx*np.cos(a)+dy*np.sin(a); q=-dx*np.sin(a)+dy*np.cos(a); ov=np.minimum(ov,np.sqrt((p/.245)**2+(q/.185)**2))
h1=h1+.22*np.exp(-((ov-1.10)/.09)**2); h1=np.where(ov<1,.02,h1); d=np.hypot(x,y); h1=np.maximum(h1,np.where(d<.10,.45+.5*np.sqrt(np.clip(1-(d/.10)**2,0,1)),0))
for i in range(4): a=np.pi/4+i*np.pi/2; d=np.hypot(x-.60*np.cos(a),y-.60*np.sin(a)); h1=np.maximum(h1,np.where(d<.06,.4+.5*np.sqrt(np.clip(1-(d/.06)**2,0,1)),0))
h1=cincin(h1); lob=(ov<1)
sr=np.abs(np.sin(th*14))**1.2; pj=.66+.10*np.cos(th*28); h2=np.where(r<.84,.22,.18)+np.where(r<pj,.26*sr,0); 
el=lambda cx,cy,a,b,t=0.,k=1.:(lambda p,q:np.sqrt(np.clip(1-(p/a)**2-(q/b)**2,0,1))*k)((x-cx)*np.cos(t)+(y-cy)*np.sin(t),-(x-cx)*np.sin(t)+(y-cy)*np.cos(t))
bd=np.maximum.reduce([el(0,.40,.085,.10,0,.85),el(0,.12,.155,.26,0,.95),el(-.10,.14,.075,.17,.35,.90),el(.10,.14,.075,.17,-.35,.90),el(0,-.20,.20,.36,0,.95),el(.06,.16,.07,.09,0,1.),el(.07,.27,.045,.05,0,1.)]); lp=.07*np.sin(x*62+y*5)*(bd>.15)*(y<.02); mhk=np.maximum.reduce([el(k*.055,.52,.03,.05,0,.7) for k in(-1,0,1)]); bln=np.where((np.hypot(x,y+.42)<.30)&(np.hypot(x,y+.31)>.27)&(y<-.42),.62,0)
h2=np.maximum.reduce([h2,np.where(bd>.02,.36+.60*bd+lp,0),np.where(mhk>.02,.4+.5*mhk,0),bln]); h2=cincin(h2)
def warna(h,lob=None): c=np.array([232,184,98.])*(.30+.74*np.clip(h,0,1)**.8)[...,None]; c*=(1+.025*nz(M,M,1.5)+.04*nz(M,M,40))[...,None]; return c if lob is None else np.where(lob[...,None],np.array([150,153,158.]),c)
tulis('emblem.jpg',np.concatenate([warna(h1,lob),warna(h2)],1),84); h=cv2.GaussianBlur(np.concatenate([h1,h2],1).astype(np.float32),(0,0),1.6); normal('emblem_n.jpg',h,5.5,84)
print({f:os.path.getsize(D+f)//1024 for f in sorted(os.listdir(D))})
