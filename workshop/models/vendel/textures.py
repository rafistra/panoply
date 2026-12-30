# tekstur buatan sendiri: lembaran perunggu berjalinan untuk helm, pita tenun mantel, kulit dan papan perisai, kayu gagang
import numpy as np,cv2,os,sys
sys.path.insert(0,'/home/claude/zirah/bengkel'); from relief import anyaman
D='/home/claude/zirah/page/armours/vendel/'; os.makedirs(D,exist_ok=True); rng=np.random.default_rng(31)
nz=lambda h,w,sx,sy=None:(lambda x:x/x.std())(cv2.GaussianBlur(rng.standard_normal((h,w)).astype(np.float32),(0,0),sigmaX=sx,sigmaY=sy or sx))
def tulis(f,im,q): open(D+f,'wb').write(cv2.imencode('.jpg',im,[1,q])[1].tobytes())
def simpan(f,im,q=74): tulis(f,np.clip(im[...,::-1],0,255).astype(np.uint8),q)
def normal(f,h,k,q=84): gx=(np.roll(h,-1,1)-np.roll(h,1,1))*k; gy=(np.roll(h,-1,0)-np.roll(h,1,0))*k; n=np.stack([-gx,gy,np.ones_like(h)],-1); n/=np.linalg.norm(n,axis=-1,keepdims=True); tulis(f,np.clip((n*.5+.5)*255,0,255).astype(np.uint8)[...,::-1],q)
def serat(H,W,dasar,gelap,n=7):
    hal=nz(H,W,34,1.0); wv=nz(H,W,130,16); y=np.linspace(0,1,H)[:,None]; s=.5+.5*np.sin((y*n*4.5+wv*.45)*2*np.pi); t=np.clip(.28*s**2+.10*hal+.09*wv+.24,0,1)[...,None]; im=np.array(dasar)*(1-t)+np.array(gelap)*t; sela=np.zeros((H,W),np.float32)
    for i in range(n): a,b=int(i*H/n),int((i+1)*H/n); im[a:b]*=1+rng.uniform(-.07,.07); sela[max(a-1,0):a+1]=1
    return im,cv2.GaussianBlur(sela,(0,0),.9)
def lembaran(W=640,H=832):      # satu cetakan: hewan berbadan pita yang saling menjalin, diapit bingkai manik; semua kotak helm memakai cetakan yang sama
    s=2; h=np.zeros((H*s,W*s),np.float32); nx,ny=6,8; mg=.085; cx=W*s*(1-2*mg)/nx; cy=H*s*(1-2*mg*W/H)/ny; x0=W*s*mg; y0=x0; lb=int(cx*.46); pt={(2,2):'-',(4,6):'|',(4,3):'|',(2,5):'-',(3,4):'|'}
    L=anyaman(nx,ny,cx,cy,{k:v for k,v in pt.items() if (k[0]+k[1])%2==0},x0,y0)
    def gor(p,w,v): cv2.polylines(h,[np.round(np.asarray(p)*16).astype(np.int32)],False,v,max(int(w),1),cv2.LINE_AA,4)
    def pita(p,sela): gor(p,lb*sela,0.); gor(p,lb,1.); gor(p,lb*.66,.42); gor(p,lb*.44,.92)
    for p,u in L:
        if not u: pita(p,1.0)
    for p,u in L:
        if u: c=np.asarray(p).mean(0); pita(c+(p-c)*.97,1.20)
    for i,j,a in((1,0,20),(5,8,200),(0,5,70),(6,3,250),(3,8,170),(3,0,350)):      # kepala hewan: mata bulat dalam lingkar, rahang melengkung
        c=np.array([x0+i*cx,y0+j*cy]); c=np.clip(c,x0+lb*.7,[W*s-x0-lb*.7,H*s-y0-lb*.7]); r=lb*.80; q=tuple(np.round(c*16).astype(int)); cv2.circle(h,q,int(r*1.22*16),0.,-1,cv2.LINE_AA,4); cv2.circle(h,q,int(r*16),1.,-1,cv2.LINE_AA,4); cv2.circle(h,q,int(r*.62*16),.25,-1,cv2.LINE_AA,4); cv2.circle(h,q,int(r*.36*16),1.,-1,cv2.LINE_AA,4)
        t=np.radians(a)+np.linspace(-.5,1.5,14); R=r*(1.25+.55*np.linspace(0,1,14)); gor(np.stack([c[0]+R*np.cos(t),c[1]+R*np.sin(t)],1),lb*.62,0.); gor(np.stack([c[0]+R*np.cos(t),c[1]+R*np.sin(t)],1),lb*.36,1.)
    b=int(W*s*.028); cv2.rectangle(h,(b,b),(W*s-b,H*s-b),1.,int(W*s*.014),cv2.LINE_AA)
    for k in range(34): 
        for (x,y) in((b*2.05+(W*s-4.1*b)*k/33,b*2.05),(b*2.05+(W*s-4.1*b)*k/33,H*s-b*2.05)): cv2.circle(h,(int(x),int(y)),int(b*.42),.8,-1,cv2.LINE_AA)
    for k in range(1,43):
        for (x,y) in((b*2.05,b*2.05+(H*s-4.1*b)*k/43),(W*s-b*2.05,b*2.05+(H*s-4.1*b)*k/43)): cv2.circle(h,(int(x),int(y)),int(b*.42),.8,-1,cv2.LINE_AA)
    h=cv2.resize(h,(W,H),interpolation=cv2.INTER_AREA); h=cv2.GaussianBlur(h,(0,0),1.1); t=np.clip(h,0,1)[...,None]; im=np.array([122,90,50.])*(1-t)+np.array([212,170,104.])*t; pat=np.clip(nz(H,W,60)*.5+nz(H,W,9)*.3-.55,0,1)[...,None]*(1-t*.75); im=im*(1-.55*pat)+np.array([78,92,72.])*.55*pat; im*=(1+.05*nz(H,W,40)+.03*nz(H,W,2))[...,None]; simpan('foil.jpg',im,84); normal('foil_n.jpg',h,2.2)
def pita_tenun(S=256):      # kisi belah ketupat, meniru tepi mantel pada pelat helm Vendel; u berulang tiap satu lebar pita
    yy,xx=np.mgrid[0:S*2,0:S*2]/(S*2.); ME,EM,GE,PU=[np.array(c,float) for c in((138,38,28),(208,160,72),(48,26,22),(222,206,170))]; im=np.broadcast_to(ME,(S*2,S*2,3)).copy(); u=(xx*2)%1-.5; v=(yy-.5)*2/.68; d=np.abs(u)+np.abs(v)*.5
    k=np.abs(yy-.5)<.34; im[k&(np.abs(d-.5)<.060)]=EM; im[k&(d<.30)]=GE; im[k&(d<.215)]=EM; im[k&(d<.10)]=ME; im[k&(d>.80)]=PU; im[k&(d>.90)]=GE
    for a,b,c in((.115,.150,GE),(.055,.115,EM),(.030,.055,GE)): im[(yy>a)&(yy<b)|(yy<1-a)&(yy>1-b)]=c
    im=cv2.resize(im.astype(np.float32),(S,S),interpolation=cv2.INTER_AREA); n=64; y,x=np.mgrid[0:S,0:S]; tn=.5+.5*np.sin(x*2*np.pi*n/S+np.where((y*n//S)%2,0,np.pi)); im*=(.80+.24*tn)[...,None]; im*=(1+.03*nz(S,S,3))[...,None]; simpan('band.jpg',im,86); normal('band_n.jpg',cv2.GaussianBlur(tn.astype(np.float32),(0,0),.8),.5)
def perisai(S=1024):
    pr,sl=serat(S,S,(181,146,100),(122,88,54)); simpan('board.jpg',pr*(1-.62*sl[...,None]),74)
    im=np.broadcast_to(np.array([134,66,36.]),(S,S,3))*(1+.055*nz(S,S,110)+.030*nz(S,S,16)+.030*nz(S,S,2.2))[...,None]; pori=np.clip(nz(S,S,.8)-1.6,0,1)[...,None]; im=im*(1-.20*pori); im*=(1-.05*sl)[...,None]; gr=np.zeros((S,S),np.uint8)
    for _ in range(46): x0,y0=rng.uniform(0,S,2); a=rng.uniform(0,np.pi); L=rng.uniform(14,95); cv2.line(gr,(int(x0),int(y0)),(int(x0+L*np.cos(a)),int(y0+L*np.sin(a))),int(rng.uniform(60,150)),1,cv2.LINE_AA)
    q=(gr/255.)[...,None]*.55; im=im*(1-q)+np.array([176,120,78.])*q; simpan('shield.jpg',im,74)
def kayu(): im,_=serat(256,1024,(186,152,106),(136,100,62),1); simpan('wood.jpg',im)
lembaran(); pita_tenun(); perisai(); kayu(); print({f:os.path.getsize(D+f)//1024 for f in os.listdir(D)})
def bilah(W=512,H=1024):      # kiri: bilah polos dengan garis tepi; kanan: bilah sempit beralur serong
    w=W//2; h=np.zeros((H,W),np.float32); y,x=np.mgrid[0:H,0:w].astype(np.float32)
    for x0 in(.055,.085,.915,.945): h[:,:w]-=.55*np.exp(-((x/w-x0)/.008)**2)
    fase=(y/H*52+np.where((y/H*6).astype(int)%2,1,-1)*x/w*3.2)%1; h[:,w:]-=.8*np.exp(-((fase-.5)/.16)**2)*(np.abs(x/w-.5)<.43); h[:,w:]-=.6*np.exp(-((np.abs(x/w-.5)-.45)/.012)**2); h=cv2.GaussianBlur(h,(0,0),1.0)
    im=np.broadcast_to(np.array([168,170,173.]),(H,W,3))*(1+.05*nz(H,W,40)+.035*nz(H,W,1.2,16)+.02*nz(H,W,2))[...,None]; t=np.clip(-h*1.1,0,1)[...,None]; im=im*(1-.62*t); kr=np.clip(nz(H,W,16)*.6+nz(H,W,4)*.4-1.15,0,1)[...,None]*.40; im=im*(1-kr)+np.array([112,78,54.])*kr; simpan('splint.jpg',im,82); normal('splint_n.jpg',h,1.6)
bilah()
