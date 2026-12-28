# singa berjalan, muka menghadap penonton (lion passant guardant), gambar sendiri bergaya akhir abad ke-12. Keluaran: tinggi relief, topeng, garis dalam
import numpy as np, cv2
from scipy.interpolate import PchipInterpolator as Pc, CubicSpline as Cs
S=1500; Wd,Hd=S,int(S*.84); Y0=.0
SK=1.10; Xg,Yg=np.meshgrid((np.arange(Wd)+.5)/S*SK-.045,(Hd-np.arange(Hd)-.5)/S*SK-.03)
def lengkung(P,n=160):
    P=np.array(P,float); t=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(P[:,:2],axis=0),axis=1))]); u=np.linspace(0,t[-1],n); return np.stack([Cs(t,P[:,0])(u),Cs(t,P[:,1])(u),Pc(t,P[:,2])(u)],1)
def sapu(P,n=160):   # medan: >0 di dalam; nilai 1-(d/r)^2 di titik terdekat, mirip gembung
    q=lengkung(P,n); f=np.full((Hd,Wd),-9.,np.float32)
    for x,y,r in q:
        kx,ky=lambda q:(q+.045)/SK*S,lambda q:Hd-(q+.03)/SK*S; x0,x1=int(kx(x-r*1.6)),int(kx(x+r*1.6))+2; y0,y1=int(ky(y+r*1.6)),int(ky(y-r*1.6))+2; x0,y0=max(x0,0),max(y0,0); a=np.s_[y0:y1,x0:x1]; d2=((Xg[a]-x)**2+(Yg[a]-y)**2)/r**2; f[a]=np.maximum(f[a],(1-d2).astype(np.float32))
    return f
def elips(x,y,a,b,sud=0): c,s=np.cos(sud),np.sin(sud); u=(Xg-x)*c+(Yg-y)*s; v=-(Xg-x)*s+(Yg-y)*c; return (1-(u/a)**2-(v/b)**2).astype(np.float32)
gb=lambda *a:np.maximum.reduce(a)
def cakar(x,y,r,arah=-1,sud=0.):   # telapak: tiga jari dan cakar
    f=elips(x,y,r*1.15,r*.80,sud)
    for k in(-1,0,1): cx,cy=x+arah*(r*.95*np.cos(sud)-k*r*.55*np.sin(sud)),y+arah*r*.95*np.sin(sud)+k*r*.50*np.cos(sud); f=gb(f,elips(cx,cy,r*.62,r*.36,sud))
    k_=[]
    for k in(-1,0,1): cx,cy=x+arah*(r*1.55*np.cos(sud)-k*r*.55*np.sin(sud)),y+arah*r*1.55*np.sin(sud)+k*r*.52*np.cos(sud); k_.append(sapu([[cx,cy,r*.17],[cx+arah*r*.30*np.cos(sud),cy+arah*r*.30*np.sin(sud)-r*.10,r*.11],[cx+arah*r*.52*np.cos(sud),cy+arah*r*.52*np.sin(sud)-r*.30,r*.03]],30))
    return f,gb(*k_)
L=[]   # lapisan dari belakang ke depan: (medan, tinggi dasar, tinggi tambahan)
# ekor: naik dari pangkal, melengkung di atas punggung
ek=sapu([[.845,.470,.024],[.930,.500,.021],[.975,.590,.019],[.930,.680,.018],[.830,.690,.018],[.765,.640,.018],[.700,.640,.017],[.655,.700,.016]],220); jb=gb(sapu([[.655,.690,.018],[.630,.735,.042],[.575,.775,.004]],60),sapu([[.655,.690,.016],[.655,.745,.030],[.640,.815,.003]],60),sapu([[.655,.690,.016],[.600,.710,.028],[.535,.710,.003]],60)); jb2=gb(sapu([[.945,.660,.012],[.985,.690,.016],[1.0,.735,.002]],40),sapu([[.80,.670,.010],[.785,.715,.014],[.80,.755,.002]],40))
L+=[(gb(ek,jb2),.10,.34),(jb,.14,.34)]
c1,k1=cakar(.868,.046,.036); c2,k2=cakar(.725,.046,.038); c3,k3=cakar(.322,.046,.038); c4,k4=cakar(.066,.522,.036,-1,-.45)
L+=[(k1,.05,.2),(gb(sapu([[.80,.400,.085],[.862,.285,.056],[.918,.190,.031],[.905,.110,.027],[.885,.055,.028]]),c1),.08,.40)]
L+=[(k4,.05,.2),(gb(sapu([[.300,.440,.066],[.205,.395,.046],[.135,.430,.033],[.085,.500,.030]]),c4),.10,.42)]
bd=gb(sapu([[.335,.445,.122],[.440,.425,.098],[.570,.425,.066],[.680,.425,.066],[.775,.420,.100]],220)); L+=[(bd,.22,.55)]
L+=[(k2,.08,.2),(gb(sapu([[.775,.415,.098],[.732,.300,.058],[.755,.205,.034],[.795,.135,.030],[.765,.075,.027],[.742,.052,.028]]),c2),.34,.50)]
L+=[(k3,.08,.2),(gb(sapu([[.350,.420,.080],[.350,.280,.045],[.363,.170,.031],[.355,.085,.030],[.340,.052,.030]]),c3),.34,.50)]
# surai: ikal bertumpuk melingkari leher
sr=[]
rng=np.random.default_rng(3)
for R_,n,r0,a0,a1 in((.150,15,.026,-.62,1.18),(.120,13,.025,-.50,1.24),(.090,11,.024,-.36,1.30)):
    for i in range(n):
        a=np.pi*(a0+(a1-a0)*i/(n-1)); tx,ty=np.cos(a),np.sin(a); pj=1+.45*max(0,-ty); x,y=.252+R_*tx*1.0,.615+R_*ty*1.02; px,py=-ty,tx; sg=1 if tx>0 else -1; dn=.018   # ikal meruncing, ujungnya melengkung ke bawah
        sr.append((R_,sapu([[x-tx*.034,y-ty*.034,r0*.7],[x,y,r0],[x+tx*.028*pj,y+ty*.028*pj-dn*.35,r0*.72],[x+tx*.044*pj+sg*.006,y+ty*.044*pj-dn*1.25,r0*.10]],40)))
# surai di leher sampai dada
for k,(y0,n) in enumerate(((.470,5),(.425,4),(.385,3))):
    for i in range(n): x=.330+(i-(n-1)/2)*.047+.012*k; sr.append((.17+.02*(2-k),sapu([[x,y0+.050,.022],[x+.004,y0+.020,.027],[x+.002,y0-.012,.019],[x-.012,y0-.040,.003]],40)))
for R_,f in sorted(sr,key=lambda q:-q[0]): L.append((f,.46+(.21-R_)*1.3,.26))
# telinga, kepala
for sg in(1,-1): L.append((sapu([[.245+sg*.058,.672,.026],[.245+sg*.076,.708,.022],[.245+sg*.084,.738,.006]],40),.62,.22))
kp=gb(elips(.245,.622,.084,.086),elips(.245,.585,.062,.070)); L.append((kp,.66,.34))
H=np.zeros((Hd,Wd),np.float32); G=np.zeros((Hd,Wd),np.float32); T=np.zeros((Hd,Wd),bool)
for f,b,a in L:
    d=f>0; h=b+a*np.sqrt(np.clip(f,0,1)); H=np.where(d,np.maximum(h,H*.0+h),H); T|=d
    e=cv2.dilate(d.astype(np.uint8),np.ones((7,7),np.uint8))-cv2.erode(d.astype(np.uint8),np.ones((3,3),np.uint8)); G=np.where(d,0,G); G=np.maximum(G,e.astype(np.float32))
def garis(P,t=.0045,kuat=1.,dalam=.10):
    global H,G
    f=sapu([[*p,t] for p in P] if len(P[0])==2 else P,120); m=np.clip(f*1.6,0,1); H=H-dalam*m; G=np.maximum(G,m*kuat)
# muka: alis, mata, hidung, kumis, mulut
for sg in(1,-1):
    X=lambda q:.245+sg*q
    garis([[X(.012),.640],[X(.030),.655],[X(.056),.650],[X(.068),.634]],.0055); 
    m=elips(X(.036),.632,.0165,.0115); H=np.where(m>0,.99,H); G=np.where(m>0,.0,G); garis([[X(.018),.632],[X(.036),.644],[X(.054),.632]],.0028); garis([[X(.018),.632],[X(.036),.620],[X(.054),.632]],.0028); p=elips(X(.034),.632,.0062,.0078); G=np.where(p>0,1,G); H=np.where(p>0,.90,H)
    garis([[X(.013),.632],[X(.014),.600],[X(.020),.582]],.0036,.8); garis([[X(.002),.568],[X(.022),.556],[X(.042),.566],[X(.050),.584]],.0042); garis([[X(.060),.606],[X(.072),.596]],.003,.6)
    for q in(.030,.040): p=elips(X(q),.572-(q-.03)*.2,.0026,.0026); G=np.where(p>0,.8,G)
hd=elips(.245,.584,.0205,.0125); H=np.where(hd>0,1.02,H); G=np.where((hd>0)&(hd<.35),1,G); garis([[.245,.574],[.245,.560]],.0034); garis([[.222,.545],[.245,.538],[.268,.545]],.0034,.9)
for a,b in(((.238,.690),(.232,.668)),((.252,.690),(.258,.668))): garis([a,((a[0]+b[0])/2,(a[1]+b[1])/2),b],.003,.7)
# otot dan bulu
garis([[.690,.500],[.665,.440],[.668,.370],[.690,.320]],.0050,.9,.08); garis([[.425,.500],[.445,.430],[.430,.350]],.0045,.8,.07)
for i,x in enumerate((.505,.545,.585)): garis([[x,.445-.004*i],[x+.012,.405],[x+.006,.365]],.0032,.55,.04)
for x,y in((.742,.330),(.752,.300)): garis([[x-.022,y],[x,y-.010],[x+.020,y-.004]],.0028,.5,.04)
for x,y in((.340,.320),(.342,.295)): garis([[x-.018,y],[x,y-.008],[x+.018,y]],.0028,.5,.04)
H=cv2.GaussianBlur(H.astype(np.float32),(0,0),1.6)*T; G=cv2.GaussianBlur(np.clip(G,0,1),(0,0),.9)
A=cv2.GaussianBlur(T.astype(np.float32),(0,0),.8)
ys,xs=np.where(T); print('kotak',xs.min()/S,xs.max()/S,(Hd-ys.max())/S,(Hd-ys.min())/S)
np.savez_compressed('singa.npz',H=H.astype(np.float16),G=G.astype(np.float16),A=A.astype(np.float16))
gx=cv2.Sobel(H,cv2.CV_32F,1,0)*18; gy=cv2.Sobel(H,cv2.CV_32F,0,1)*18; n=np.dstack([-gx,gy,np.ones_like(H)]); n/=np.linalg.norm(n,axis=2,keepdims=True); l=np.clip(n@np.array([-.45,.55,.70]),0,1)
em=np.array([60,165,225.]); im=(np.array([38,32,160.])*(1-A[...,None])+A[...,None]*em*(.30+.85*l[...,None])*(1-.75*G[...,None]*A[...,None])); cv2.imwrite('/tmp/singa.png',cv2.resize(np.clip(im,0,255).astype(np.uint8),(1000,840),interpolation=cv2.INTER_AREA))
