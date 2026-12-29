import numpy as np,cv2
rng=np.random.default_rng(8)
def simpan_n(f,H,k):
    gx=(np.roll(H,-1,1)-np.roll(H,1,1))/2; gy=np.gradient(H,axis=0); n=np.stack([-gx*k,gy*k,np.ones_like(H)],-1); n/=np.linalg.norm(n,axis=-1,keepdims=True); cv2.imwrite(f,np.clip((n[...,::-1]*.5+.5)*255+.5,0,255).astype(np.uint8))
def der(W,H,s): n=np.tile(rng.standard_normal((H,W)).astype(np.float32),(3,3)); n=cv2.GaussianBlur(n,(0,0),s)[H:2*H,W:2*W]; return n/n.std()
# atlas: atas = baris beranyam tali rapat (kebiki), bawah = baris terakhir berpernis dengan jahitan silang merah (hishinui). 4 sisik per ubin
W,H=512,512; y,x=np.mgrid[0:H,0:W].astype(np.float32); u=x/W
def sisik(v):   # permukaan sisik berpernis: kepala miring membulat, saling tindih
    q=u*4; f=q%1; kep=.055*(f-.35)**2*4; hh=.35+.35*f; tinggi=np.where(v>kep+.004,hh,-.25); return tinggi,v>kep+.004
v=y/H; hs,ad=sisik(v*1.0); lt=(v>.135)
q=(u*8)%1; tl=np.sqrt(np.clip(1-(2*q-1)**2*1.02,0,1)); kep_=.5+.5*np.sin(2*np.pi*(v*26+np.abs(q-.5)*1.6)); Hl=tl*2.2+kep_*tl*.45
A_h=np.where(lt,1.0+Hl*3.0,hs*2.2); al=np.where(lt,.30+.62*tl**.7*(.80+.20*kep_),np.where(ad,.030+.02*((u*4)%1),.012)); al=al*(1-.45*np.exp(-((v-.145)/.02)**2)*lt)*(1-.35*np.clip((v-.94)/.06,0,1)); ra=np.where(lt,.80,.26)
B_h=hs*2.6; bl=np.stack([np.where(ad,.028+.022*((u*4)%1),.012)]*3,-1); rb=np.full((H,W),.24,np.float32)
def silang(im,hh,c0,n,r,wd):
    m=np.zeros((H,W),np.uint8)
    for k in range(-1,n+1):
        a=(k+.12)/n*W;b=(k+.88)/n*W; y0,y1=int((c0-r)*H),int((c0+r)*H)
        for p,q_ in(((a,y0),(b,y1)),((a,y1),(b,y0))): cv2.line(m,(int(p[0]),p[1]),(int(q_[0]),q_[1]),255,wd,cv2.LINE_AA)
    return m/255.
for c0 in(.38,.66):
    m=silang(None,None,c0,4,.085,20); s_=.75+.25*np.sin((x+y)*.55); bl=bl*(1-m[...,None])+np.array([.055,.075,.62])*(s_*m)[...,None]; B_h=B_h*(1-m)+(3.4+.5*s_)*m; rb=rb*(1-m)+.8*m
col=np.concatenate([np.stack([al]*3,-1),bl],0); col=col*(1+.03*np.tile(der(W,H,2.),(2,1)))[...,None]
srgb=lambda c:np.where(c<=.0031308,c*12.92,1.055*np.clip(c,0,1)**(1/2.4)-.055)
cv2.imwrite('page/textures/sane.jpg',np.clip(srgb(col)*255,0,255).astype(np.uint8),[1,92]); r_=np.concatenate([ra,rb]); cv2.imwrite('page/textures/sane_r.jpg',np.clip(np.stack([np.zeros_like(r_),r_,np.zeros_like(r_)],-1)*255,0,255).astype(np.uint8),[1,92]); simpan_n('page/textures/sane_n.png',np.concatenate([A_h,B_h]).astype(np.float32),.9)
# kulit bermotif (egawa): kisi belah ketupat dengan bunga, rancangan rekaan
W=H=768; im=np.full((H,W,3),(150,196,214),np.float32); nila=(92,52,38); mrh=(52,62,168); hj=(74,104,66)
def garis(p,q,w,c): cv2.line(im,p,q,c,w,cv2.LINE_AA)
S=2; 
for k in range(-W,2*W,W//S):
    for o,w,c in((0,30,nila),(0,16,(150,196,214)),(0,5,mrh)): 
        garis((k-40,-40),(k+W+40,W+40),w,c); garis((k+W+40,-40),(k-40,W+40),w,c)
def bunga(cx,cy,R,c1,c2):
    for i in range(8): a=i*np.pi/4; p=(int(cx+np.cos(a)*R*.62),int(cy+np.sin(a)*R*.62)); cv2.ellipse(im,p,(int(R*.42),int(R*.25)),np.degrees(a),0,360,c1,-1,cv2.LINE_AA); cv2.ellipse(im,p,(int(R*.30),int(R*.10)),np.degrees(a),0,360,(196,220,232),-1,cv2.LINE_AA)
    cv2.circle(im,(int(cx),int(cy)),int(R*.27),c2,-1,cv2.LINE_AA); cv2.circle(im,(int(cx),int(cy)),int(R*.12),(196,220,232),-1,cv2.LINE_AA)
st=W//S
for i in range(-1,S+1):
    for j in range(-1,S+1):
        cx,cy=(i+.5)*st,(j+0)*st; bunga(cx,cy,st*.23,nila,mrh)
        cx,cy=(i+0)*st,(j+.5)*st; bunga(cx,cy,st*.23,hj,mrh)
        for a in range(4): t=a*np.pi/2; 
im=im*(1+.05*der(W,H,40)+.035*der(W,H,1.3)+.03*der(W,H,7))[...,None]; cv2.imwrite('page/textures/egawa.jpg',np.clip(im,0,255).astype(np.uint8),[1,90])
# bulu
W=H=512; n=der(W,H,1.1); n=cv2.filter2D(np.tile(n,(3,3)),-1,np.pad(np.eye(23,dtype=np.float32)*0+np.diag(np.ones(23,np.float32)),0)/23)[H:2*H,W:2*W]; n/=n.std(); simpan_n('page/textures/fur_n.png',(n*1.6).astype(np.float32),1.6); cv2.imwrite('page/textures/fur_w.jpg',np.clip((.62+.22*n)[...,None]*np.ones(3)*255,0,255).astype(np.uint8),[1,88])
a=cv2.imread('page/textures/sane.jpg'); b=cv2.resize(cv2.imread('page/textures/egawa.jpg'),(1024,1024)); cv2.imwrite('tt.jpg',np.hstack([a,b]))
