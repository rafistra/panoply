# tekstur buatan sendiri: lempeng tanduk, ujung selempang, pita helm berukir, muka perisai kayu berukir
import numpy as np,cv2,os
D='/home/claude/zirah/page/armours/moro/'; os.makedirs(D,exist_ok=True); rng=np.random.default_rng(19)
nz=lambda h,w,sx,sy=None:(lambda x:x/x.std())(cv2.GaussianBlur(np.tile(rng.standard_normal((h,w)).astype(np.float32),(3,3)),(0,0),sigmaX=sx,sigmaY=sy or sx)[h:2*h,w:2*w])
tulis=lambda f,im,q:open(D+f,'wb').write(cv2.imencode('.jpg',im,[1,q])[1].tobytes()); simpan=lambda f,im,q=80:tulis(f,np.clip(im[...,::-1],0,255).astype(np.uint8),q); kain=lambda h,w:(.86+.16*(np.indices((h,w)).sum(0)//2%2))*(1+.05*nz(h,w,2)+.05*nz(h,w,50))
def normal(f,h,k,q=80): gx=np.gradient(h,axis=1)*2*k; gy=np.gradient(h,axis=0)*2*k; n=np.stack([-gx,gy,np.ones_like(h)],-1); n/=np.linalg.norm(n,axis=-1,keepdims=True); tulis(f,np.clip((n*.5+.5)*255,0,255).astype(np.uint8)[...,::-1],q)
def tanduk(S=1024):      # empat ragam lempeng berdampingan; serat memanjang, tepi lebih cokelat
    y,x=np.mgrid[:S,:S]/S; u=(x*4)%1; t=.5*nz(S,S,3,90)+.35*nz(S,S,12,160)+.25*nz(S,S,60); im=np.array([80,69,62.])*(1+.13*t)[...,None]; e=np.minimum(np.minimum(u,1-u)*2.2,np.minimum(y,1-y)*3); k=np.clip(1-e/.16,0,1)[...,None]*.45; im=im*(1-k)+np.array([122,86,58.])*k; g=np.clip(nz(S,S,30,120)*.6-.55,0,1)[...,None]*.40; im=im*(1-g)+np.array([122,104,88.])*g
    l=np.zeros((S,S),np.uint8)
    for p in range(4):
        for q in np.arange(.03,1,.045):
            for a in(.045,.955): cv2.circle(l,(int((p+a)*S/4),int(q*S)),3,1,-1)
    im[l>0]*=.35; simpan('horn.jpg',im,80)
def selempang(W=256,H=1024):
    im=np.broadcast_to(np.array([140,36,46.]),(H,W,3)).copy(); y,x=np.mgrid[:H,:W]; v,u=y/H,x/W; K,G=(204,160,70),(40,62,52)
    for a,b,c in((.05,.09,K),(.91,.95,K)): im[(u>a)&(u<b)]=c
    for a,b,c in((.62,.635,K),(.65,.70,G),(.715,.73,K),(.93,.95,K),(.96,.985,G)): im[(v>a)&(v<b)]=c
    z=(v>.745)&(v<.915)&(u>.1)&(u<.9); p=np.abs(((u-.1)/.8*4)%1-.5)*2+np.abs(((v-.745)/.17*2)%1-.5)*2; im[z&(p<.62)]=K; im[z&(p<.30)]=G; simpan('sash.jpg',im*kain(H,W)[...,None],80)
def sulur(h,x0,x1,y,r,n,t):      # sulur berpilin yang berulang
    for i in range(n):
        cx=x0+(x1-x0)*(i+.5)/n; s=1 if i%2 else -1; a=np.linspace(0,2.4*np.pi,40); q=r*(1-a/(2.9*np.pi)); cv2.polylines(h,[np.int32(np.stack([cx+q*np.cos(a),y+s*q*np.sin(a)],1)*8)],False,1.,t,cv2.LINE_AA,3)
def pita(W=1024,H=128):
    k=2; h=np.zeros((H*k,W*k),np.float32); sulur(h,0,W*k,H*k/2,H*k*.30,14,9)
    for y in(.09,.91): cv2.line(h,(0,int(y*H*k)),(W*k,int(y*H*k)),1.,10)
    h=cv2.GaussianBlur(cv2.resize(h,(W,H),interpolation=cv2.INTER_AREA),(0,0),1.); im=np.array([92,72,38.])*(1-h[...,None])+np.array([186,152,86.])*h[...,None]; simpan('band.jpg',im*(1+.06*nz(H,W,12))[...,None],82); normal('band_n.jpg',h*3,.8,82)
def perisai(S=1024):
    y,x=np.mgrid[:S,:S]; X,Y=(x+.5)/S-.5,(y+.5)/S-.5; r=np.hypot(X,Y)/.5; a=np.arctan2(X,Y)/(2*np.pi)+.5; h=np.zeros((S,S),np.float32); P=np.zeros((160,3840),np.float32); sulur(P,0,3840,80,58,30,9); m=(r>.80)&(r<.965); h[m]=P[np.clip(((r[m]-.80)/.165*160).astype(int),0,159),(a[m]*3839).astype(int)]
    for c,w in((.79,.008),(.975,.008),(.33,.010),(.20,.007)): h=np.maximum(h,np.clip(1.6-np.abs(r-c)/w,0,1))
    bg=np.clip(np.cos(a*2*np.pi*12)*3,0,1)*((r>.215)&(r<.31)); h=np.maximum(h,bg); h=np.maximum(h,np.clip(np.cos(a*2*np.pi*8)*3,0,1)*((r>.06)&(r<.18))); h=cv2.GaussianBlur(h.astype(np.float32),(0,0),1.1)
    c=np.array([122,66,36.])*(1+.10*nz(S,S,4,70)+.08*nz(S,S,50))[...,None]; uk=((r>.785)|(r<.34))[...,None]; im=np.where(uk,c*(.62+.62*h[...,None]),c); simpan('shield.jpg',im,80); normal('shield_n.jpg',h*3,.8,80)
if __name__=='__main__': tanduk(); selempang(); pita(); perisai(); print({f:os.path.getsize(D+f)//1024 for f in sorted(os.listdir(D))})
