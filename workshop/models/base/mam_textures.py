# lempeng jawshan bertali sutra, pita helm bersulur emas, muka perisai
import numpy as np, cv2
rng=np.random.default_rng(4); W=1024
def d(s,sh,a=1): x=cv2.GaussianBlur(rng.standard_normal(sh).astype(np.float32),(0,0),s); return x/x.std()*a
def normal(hh,k):
    hh=hh.astype(np.float32); gx=cv2.Sobel(hh,cv2.CV_32F,1,0,ksize=3)*k; gy=cv2.Sobel(hh,cv2.CV_32F,0,1,ksize=3)*k; n=np.dstack([-gx,-gy,np.ones_like(hh)]); n/=np.linalg.norm(n,axis=2,keepdims=True); return n
# ubin 1024x1024: separuh atas = satu baris berisi 3 lempeng (6 cm), separuh bawah = polos
H=512; n=3; w=W/n; X,Y=np.meshgrid(np.arange(W),np.arange(H)); hh=np.zeros((H,W),np.float32); col=np.zeros((H,W,3),np.float32); ro=np.full((H,W),.36,np.float32); me=np.ones((H,W),np.float32)
x=(X%w)/w; y=Y/H; bul=np.clip((np.sqrt(((x-.5)/.5)**2*(y<.14)+(np.clip(.14-y,0,1)/.14)**2)-1)*8,0,1)*(y<.14)   # ujung atas membulat
rib=np.exp(-((x-.52)/.16)**2); tep=np.clip(np.minimum(x,1-x)/.035,0,1); hh=.35+.50*rib*np.clip((y-.05)/.1,0,1); hh*=tep; hh*=1-bul
base=np.array([168,163,158],np.float32); base2=np.array([60,56,54],np.float32); f=(.62+.30*rib+.05*d(3,(H,W))+.05*d(30,(H,W)))*(.35+.65*tep)*(1-.75*bul); col=base[None,None]*f[...,None]
gold=np.array([70,150,205],np.float32)       # garis emas tipis di tepi atas
def tali(x0,y0,x1,y1,t=.030):
    global hh,col,ro,me
    dx,dy=(x1-x0),(y1-y0); L=np.hypot(dx,dy*1.5); q=np.clip(((x-x0)*dx+(y-y0)*1.5*dy*1.5)/(L*L),0,1); di=np.hypot(x-x0-q*dx,(y-y0-q*dy)*1.5); m=np.clip((t-di)/.010,0,1); tw=.5+.5*np.sin((q*L)*90)
    hh=hh*(1-m)+(1.05+.12*tw)*m; c=np.array([40,34,168],np.float32)[None,None]*(.72+.34*tw)[...,None]; col=col*(1-m[...,None])+c*m[...,None]; ro=ro*(1-m)+.75*m; me=me*(1-m)
for xx in(.30,.72): tali(xx,.20,xx,.36); tali(xx,.60,xx,.74)
tali(.02,.48,.98,.48,.026); tali(.30,.885,.72,.885,.024)
def tulis(nm,a,b,c,m_): cv2.imwrite(f'page/textures/{nm}.jpg',np.clip(a,0,255).astype(np.uint8),[1,90]); cv2.imwrite(f'page/textures/{nm}_n.png',(np.clip(normal(b,5.)[...,::-1]*[1,1,1]*.5+.5,0,1)*255).astype(np.uint8)); r=np.dstack([m_*255,c*255,np.zeros_like(c)]); cv2.imwrite(f'page/textures/{nm}_r.jpg',np.clip(r,0,255).astype(np.uint8),[1,92])
pol=np.tile(np.array([78,74,72],np.float32),(H,W,1))*(1+.05*d(20,(H,W)))[...,None]
tulis('jawshan',np.vstack([col,pol]),np.vstack([hh,np.zeros((H,W),np.float32)+.3]),np.vstack([ro,np.full((H,W),.45,np.float32)]),np.vstack([me,np.ones((H,W),np.float32)]))
# pita sulur: 1024x256, berulang mendatar
H2=256; a=np.zeros((H2,W),np.uint8)
def garis(p,t): cv2.polylines(a,[np.round(np.array(p)*8).astype(np.int32)],False,255,t,cv2.LINE_AA,3)
for r_ in range(-1,5):
    x0=r_*256; t=np.linspace(0,1,60); garis(np.stack([x0+256*t,128+44*np.sin(2*np.pi*t)],1),9)
    for s_,cx,cy in((1,64,150),(-1,192,106)):
        th=np.linspace(0,2.6*np.pi,70); rr=46*(1-th/th[-1])**.8+4; garis(np.stack([x0+cx+rr*np.cos(th+np.pi/2*s_),cy+s_*rr*np.sin(th+np.pi/2)*1.],1),7); cv2.circle(a,(int(x0+cx),int(cy)),10,255,-1,cv2.LINE_AA)
        for q in(-1,1): cv2.ellipse(a,(int(x0+cx+q*62),int(cy-s_*58)),(20,9),q*s_*35,0,360,255,-1,cv2.LINE_AA)
for y0 in(12,H2-13): cv2.line(a,(0,y0),(W,y0),255,8,cv2.LINE_AA)
m=cv2.GaussianBlur(a,(0,0),1.2).astype(np.float32)/255; c=np.array([92,178,232],np.float32)*m[...,None]*(1+.06*d(8,(H2,W)))[...,None]+np.array([46,36,34],np.float32)*(1-m[...,None])
tulis('band',c,cv2.GaussianBlur(m,(0,0),2)*1.2,.55-.25*m,.4+.6*m)
# muka perisai: lingkaran berpola geometris (rekaan)
N_=1024; Y3,X3=np.mgrid[0:N_,0:N_]; r=np.hypot(X3-511.5,Y3-511.5)/512; th=np.arctan2(Y3-511.5,X3-511.5); im=np.zeros((N_,N_,3),np.float32); im[:]=(38,30,120)
pg=lambda m,c:im.__setitem__(m,c); em=(64,160,214); ht=(34,28,26); kr=(196,222,236)
pg(r>.90,ht); pg((r>.80)&(r<=.815)|(r>.885)&(r<=.90),em); z=np.abs(((th/(2*np.pi)*24)%1)-.5)*2; pg((r>.815)&(r<=.885)&(np.abs((r-.85)/.028)+z<1.),em)
ro_=.60+.13*np.cos(8*th); pg(r<ro_+.022,em); pg(r<ro_,(96,58,26)); st=.40+.10*np.abs(((th/(2*np.pi)*8)%1)-.5)*2; pg(r<st+.02,em); pg(r<st,(38,30,120)); ro2=.27+.05*np.cos(16*th); pg(r<ro2,kr); pg(r<ro2-.02,(96,58,26)); pg(r<.20,em)
im=cv2.GaussianBlur(im,(0,0),1.1); im*=(1+d(50,(N_,N_),.05)+d(5,(N_,N_),.025))[...,None]; g_=np.zeros((N_,N_),np.uint8)
for _ in range(38): p=rng.uniform(100,924,2); an=rng.uniform(0,6.3); l=rng.uniform(20,120); cv2.line(g_,tuple(int(q) for q in p),(int(p[0]+l*np.cos(an)),int(p[1]+l*np.sin(an))),int(rng.uniform(60,170)),1,cv2.LINE_AA)
q=(g_/255.)[...,None]; im=im*(1-q)+np.array([170,195,205])*q; cv2.imwrite('page/textures/turs.jpg',np.clip(im,0,255).astype(np.uint8),[1,90])
