# tekstur buatan sendiri: muka dan papan perisai, kayu gagang, lapis perak berhias jalinan
import numpy as np,cv2,os
D='/home/claude/zirah/page/armours/gjermundbu/'; os.makedirs(D,exist_ok=True); rng=np.random.default_rng(23)
nz=lambda h,w,sx,sy=None:(lambda x:x/x.std())(cv2.GaussianBlur(rng.standard_normal((h,w)).astype(np.float32),(0,0),sigmaX=sx,sigmaY=sy or sx))
def tulis(f,im,q): open(D+f,'wb').write(cv2.imencode('.jpg',im,[1,q])[1].tobytes())
def simpan(f,im,q=84): tulis(f,np.clip(im[...,::-1],0,255).astype(np.uint8),q)
def normal(f,h,k,q=84): gx=(np.roll(h,-1,1)-np.roll(h,1,1))*k; gy=(np.roll(h,-1,0)-np.roll(h,1,0))*k; n=np.stack([-gx,gy,np.ones_like(h)],-1); n/=np.linalg.norm(n,axis=-1,keepdims=True); tulis(f,np.clip((n*.5+.5)*255,0,255).astype(np.uint8)[...,::-1],q)
def serat(H,W,dasar,gelap,n=7):      # serat mendatar, n papan bertumpuk
    hal=nz(H,W,34,1.0); wv=nz(H,W,130,16); y=np.linspace(0,1,H)[:,None]; s=.5+.5*np.sin((y*n*4.5+wv*.45)*2*np.pi); t=np.clip(.28*s**2+.10*hal+.09*wv+.24,0,1)[...,None]; im=np.array(dasar)*(1-t)+np.array(gelap)*t; sela=np.zeros((H,W),np.float32)
    for i in range(n): a,b=int(i*H/n),int((i+1)*H/n); im[a:b]*=1+rng.uniform(-.07,.07); sela[max(a-1,0):a+1]=1
    return im,cv2.GaussianBlur(sela,(0,0),.9)
def perisai(S=1024):
    pr,sl=serat(S,S,(181,146,100),(122,88,54)); simpan('board.jpg',pr*(1-.62*sl[...,None]),80)
    yy,xx=np.mgrid[0:S*2,0:S*2].astype(np.float32); x=(xx/(2*S)-.5)*2; y=(.5-yy/(2*S))*2; r=np.hypot(x,y); th=np.arctan2(y,x); ME,KR,HI=np.array([142,42,30.]),np.array([222,208,176.]),np.array([40,32,27.])
    f=((th-1.05*(r-.17))/(2*np.pi)*8)%2; pt=(f<1)[...,None]; im=np.where(pt,ME,KR); d=np.minimum(np.abs(f-np.round(f)),1)*np.pi*2*r/8; g=np.clip((.0085-d)/.002,0,1)[...,None]; im=im*(1-g)+HI*g      # delapan juring melengkung merah dan putih
    im=cv2.resize(im.astype(np.float32),(S,S),interpolation=cv2.INTER_AREA); kain=.5+.5*np.sin(np.arange(S)*2.0)[None]*np.sin(np.arange(S)*2.0)[:,None]
    im*=(1+.045*nz(S,S,70)+.022*nz(S,S,6)+.020*nz(S,S,22,1.1)+.012*kain)[...,None]; im*=(1-.22*sl)[...,None]
    aus=np.clip((nz(S,S,4)+.8*nz(S,S,22)-2.5)/.6,0,1)[...,None]*.55; im=im*(1-aus)+np.array([168,136,96])*aus; gr=np.zeros((S,S),np.uint8)
    for _ in range(34): x0,y0=rng.uniform(0,S,2); a=rng.uniform(0,np.pi); L=rng.uniform(14,95); cv2.line(gr,(int(x0),int(y0)),(int(x0+L*np.cos(a)),int(y0+L*np.sin(a))),int(rng.uniform(60,160)),1,cv2.LINE_AA)
    q=(gr/255.)[...,None]*.7; im=im*(1-q)+np.array([150,120,84])*q; simpan('shield.jpg',im,82)
def kayu():
    im,_=serat(256,1024,(186,152,106),(136,100,62),1); simpan('wood.jpg',im)
def perak(W=1024,H=256):      # jalinan dua pita bergaya abad ke-10 di atas perak; garisnya gelap
    s=3; h=np.zeros((H*s,W*s),np.float32); x=np.linspace(0,W*s,900); A=H*s*.27; c=H*s/2; per=W*s/4
    P=[np.stack([x,c+A*sg*np.sin(x/per*2*np.pi)],1) for sg in(1,-1)]; lb=int(H*s*.150)
    def gor(p,w,v): cv2.polylines(h,[np.round(p*16).astype(np.int32)],False,v,w,cv2.LINE_AA,4)
    def pita(p): gor(p,lb+26,0.); gor(p,lb,1.); gor(p,int(lb*.46),.35); gor(p,int(lb*.30),.95)
    for p in P: pita(p)
    for i in range(9):      # atas-bawah bergantian pada tiap silangan
        x0=i*per/2; k=np.abs(x-x0)<per*.13; pita(P[i%2][k]) if k.sum()>2 else None
    for i in range(8):      # simpul bulat di dalam tiap lengkung
        c0=(int((i+.5)*per/2),int(c)); cv2.circle(h,c0,int(H*s*.085),1.,-1,cv2.LINE_AA); cv2.circle(h,c0,int(H*s*.045),.2,-1,cv2.LINE_AA)
    for y0 in(.055,.945): cv2.line(h,(0,int(H*s*y0)),(W*s,int(H*s*y0)),1.,int(H*s*.035),cv2.LINE_AA)
    h=cv2.resize(h,(W,H),interpolation=cv2.INTER_AREA); h=cv2.GaussianBlur(h,(0,0),.8); t=np.clip(h,0,1)[...,None]; im=np.array([58,54,50.])*(1-t)+np.array([205,203,196.])*t; im*=(1+.05*nz(H,W,30)+.03*nz(H,W,2))[...,None]; simpan('silver.jpg',im,86); normal('silver_n.jpg',h,1.5)
perisai(); kayu(); perak(); print({f:os.path.getsize(D+f)//1024 for f in os.listdir(D)})
