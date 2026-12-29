# lempeng lamelar (4 ragam baja, 4 ragam kulit lak), baja helm bersulur, anyaman -> page/armours/mongol
import numpy as np, cv2
O='/home/claude/zirah/page/armours/mongol/'; rng=np.random.default_rng(12)
def d(s,sh,a=1): x=cv2.GaussianBlur(rng.standard_normal(sh).astype(np.float32),(0,0),s); return x/x.std()*a
def normal(hh,k):
    hh=hh.astype(np.float32); gx=cv2.Sobel(hh,cv2.CV_32F,1,0,ksize=3)*k; gy=cv2.Sobel(hh,cv2.CV_32F,0,1,ksize=3)*k; n=np.dstack([-gx,-gy,np.ones_like(hh)]); return n/np.linalg.norm(n,axis=2,keepdims=True)
Wc,Hc=256,512; H,W=Hc*2,Wc*4; hh=np.zeros((H,W),np.float32); col=np.zeros((H,W,3),np.float32); ro=np.zeros((H,W),np.float32); me=np.zeros((H,W),np.float32)
Y,X=np.mgrid[0:Hc,0:Wc].astype(np.float32); PJ=8.0; LB=2.3; mx=X/Wc*LB; my=Y/Hc*PJ      # sentimeter di lempeng 2,3 x 8 cm
def cell(r,c):
    s=(slice(r*Hc,(r+1)*Hc),slice(c*Wc,(c+1)*Wc)); n1,n2,n3=d(2,(Hc,Wc)),d(14,(Hc,Wc)),d(45,(Hc,Wc)); gores=cv2.GaussianBlur(rng.standard_normal((Hc,Wc)).astype(np.float32),(0,0),sigmaX=.7,sigmaY=14); gores/=gores.std()
    tp=np.clip(np.minimum(mx,LB-mx)/.10,0,1); h=.30+.10*tp+.008*n2+.0022*gores
    if r==0: base=np.array([172,176,178],np.float32)*(1,.96,1.05,.90)[c]; f=1+.022*gores+.05*n2+.05*n3; karat=np.clip((n2+.6*n3-2.2)*.6,0,.35)*(1-.0*my); k=base*f[...,None]; k=k*(1-karat[...,None])+np.array([48,66,92],np.float32)*karat[...,None]; rr=.36+.05*n3+.25*karat; m=.97-.45*karat
    else: base=np.array([30,34,104],np.float32)*(1,.86,1.12,.95)[c]; f=1+.05*n2+.07*n3; aus=np.clip((n1*.4+n2-1.9),0,.6)*np.clip(1-tp+.35,0,1); k=base*f[...,None]; k=k*(1-aus[...,None])+np.array([70,92,120],np.float32)*aus[...,None]; rr=.36+.05*n3+.3*aus; m=np.zeros_like(rr)
    k*=(.55+.45*tp)[...,None]; k*=(1-.55*np.clip((my-5.4)/1.6,0,1))[...,None]      # gelap di bawah, tertindih baris berikutnya
    al=[k,h,rr,m]
    def lubang(x,y,q=.13): a=np.clip((q-np.hypot(mx-x,my-y))/.03,0,1); al[1]-=.30*a; al[0][:]=al[0]*(1-.85*a)[...,None]; al[2]+=.4*a; al[3]=al[3]*(1-a)
    def tali(x0,y0,x1,y1,t=.16):
        dx,dy=x1-x0,y1-y0; L=np.hypot(dx,dy); q=np.clip(((mx-x0)*dx+(my-y0)*dy)/(L*L),0,1); di=np.hypot(mx-x0-q*dx,my-y0-q*dy); a=np.clip((t-di)/.05,0,1); by=np.clip((t+.12-di)/.12,0,1)*(1-a); al[0][:]=al[0]*(1-.5*by)[...,None]
        al[1]=al[1]*(1-a)+(.50+.55*np.sqrt(np.clip(1-(di/t)**2,0,1)))*a; ck=np.array([120,165,196] if r==0 else [126,174,206],np.float32)*(.80+.25*np.sqrt(np.clip(1-(di/t)**2,0,1))+.06*n1)[...,None]; al[0][:]=al[0]*(1-a[...,None])+ck*a[...,None]; al[2]=al[2]*(1-a)+.85*a; al[3]=al[3]*(1-a)
    # delapan lubang: dua pasang di atas, dua pasang di bawah; tali kulit melintang dekat tepi atas dan jahitan tegak
    for x in(.62,1.68):
        for y in(1.05,2.15,5.7,6.7): lubang(x,y)
    tali(.62,1.05,.62,2.15); tali(1.68,1.05,1.68,2.15); tali(-.3,.62+.99,.62,1.61,.13); tali(1.68,1.61,2.6,1.61,.13); tali(-.3,4.55,2.6,4.55,.14)
    col[s],hh[s],ro[s],me[s]=al
for r in(0,1):
    for c in range(4): cell(r,c)
cv2.imwrite(O+'lamellar.jpg',np.clip(col,0,255).astype(np.uint8),[1,90]); cv2.imwrite(O+'lamellar_n.jpg',(np.clip(normal(hh,3.2)[...,::-1]*.5+.5,0,1)*255).astype(np.uint8),[1,90]); r_=np.dstack([me*255,ro*255,0*ro]); cv2.imwrite(O+'lamellar_r.jpg',np.clip(r_,0,255).astype(np.uint8),[1,92])
# pita helm: ombak awan berlapis emas di baja gelap, 1024x256
H2,W2=256,1024; a=np.zeros((H2,W2),np.uint8)
def garis(p,t): cv2.polylines(a,[np.round(np.array(p)*8).astype(np.int32)],False,255,t,cv2.LINE_AA,3)
for q in range(-1,9):
    x0=q*128+64
    for s_ in(1,-1): th=np.linspace(0,2.3*np.pi,60); rr=34*(1-th/th[-1])**.75+3; garis(np.stack([x0+s_*(26-rr*np.cos(th)),118-rr*np.sin(th)*1.],1),8)
    garis([[x0-60,176],[x0-30,160],[x0,184],[x0+30,160],[x0+60,176],[x0+68,176]],8)
for y0 in(16,H2-17): cv2.line(a,(0,y0),(W2,y0),255,9,cv2.LINE_AA)
m=cv2.GaussianBlur(a,(0,0),1.1).astype(np.float32)/255; c=np.array([84,170,226],np.float32)*m[...,None]*(1+.06*d(8,(H2,W2)))[...,None]+np.array([70,64,62],np.float32)*(1-m[...,None])*(1+.08*d(12,(H2,W2)))[...,None]
cv2.imwrite(O+'band.jpg',np.clip(c,0,255).astype(np.uint8),[1,90]); cv2.imwrite(O+'band_n.jpg',(np.clip(normal(cv2.GaussianBlur(m,(0,0),2)*1.2,4.)[...,::-1]*.5+.5,0,1)*255).astype(np.uint8),[1,90]); cv2.imwrite(O+'band_r.jpg',np.clip(np.dstack([np.full_like(m,245),(.46-.18*m)*255,0*m]),0,255).astype(np.uint8),[1,92])
