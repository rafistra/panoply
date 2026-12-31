# latar halaman bergaya gambar tangan: pesisir (Nias, Bugis, Moro, Champa, Jawa), candi (Khmer),
# perbukitan (Toraja, Alor, Kayan), dan pagoda (Burma). Jalankan dari akar repo; tambahkan nama latar untuk membuat sebagian saja.
import numpy as np,cv2
from PIL import Image
OUT='assets/images/background_%s.webp'; INK=(38,30,24)
def nz(rng,h,w,s): x=cv2.GaussianBlur(rng.standard_normal((h,w)).astype(np.float32),(0,0),s); return x/x.std()
class Latar:
    def __init__(s,w,h,seed): s.w,s.h,s.k=w,h,2; s.rng=np.random.default_rng(seed); s.im=np.zeros((h*2,w*2,3),np.float32); s.im[:]=(214,194,146)
    def goyang(s,p,a=2.2):      # garis tangan: titik dirapatkan lalu digeser sedikit
        p=np.asarray(p,float)*s.k; o=[]
        for i in range(len(p)): q,r=p[i],p[(i+1)%len(p)]; n=max(1,int(np.hypot(*(r-q))/14)); o+=[q+(r-q)*j/n for j in range(n)]
        o=np.array(o); d=cv2.GaussianBlur(s.rng.standard_normal((len(o),2)).astype(np.float32),(0,0),1.2) if len(o)>4 else 0*o; return np.int32((o+d*a)*8)
    def bidang(s,p,c,garis=3,warna=INK,a=2.2):
        q=s.goyang(p,a); m=np.zeros(s.im.shape[:2],np.uint8); cv2.fillPoly(m,[q],255,cv2.LINE_AA,3); m=(m/255.)[...,None]; t=1+.05*nz(s.rng,s.h//4,s.w//4,9); t=cv2.resize(t.astype(np.float32),(s.w*2,s.h*2))[...,None]; s.im=s.im*(1-m)+np.array(c,np.float32)*t*m
        if garis: cv2.polylines(s.im,[q],True,warna,garis,cv2.LINE_AA,3)
    def garis(s,p,c=INK,t=3): q=np.int32(np.asarray(p,float)*s.k*8); cv2.polylines(s.im,[q],False,c,t,cv2.LINE_AA,3)
    def bingkai(s,luar,emas,motif):
        w,h=s.w,s.h; b=30
        for P in([(0,0),(w,0),(w,b),(0,b)],[(0,h-b),(w,h-b),(w,h),(0,h)],[(0,0),(b,0),(b,h),(0,h)],[(w-b,0),(w,0),(w,h),(w-b,h)]): s.bidang(P,luar,0)
        n=int(w/34); [motif(s,(i+.5)*w/n,y) for i in range(n) for y in(b/2,h-b/2)]; n=int(h/34); [motif(s,x,(i+.5)*h/n) for i in range(1,n-1) for x in(b/2,w-b/2)]
        for d,c,t in((b,emas,10),(b-3,INK,3),(b+4,INK,3),(4,INK,3)): cv2.rectangle(s.im,(d*2,d*2),((w-d)*2,(h-d)*2),c,t,cv2.LINE_AA)
    def simpan(s,nm):
        im=cv2.resize(s.im,(s.w,s.h),interpolation=cv2.INTER_AREA); g=1+.045*nz(s.rng,s.h,s.w,38)+.022*nz(s.rng,s.h,s.w,1.1)+.02*nz(s.rng,s.h,s.w,5); Image.fromarray(np.clip(im*g[...,None],0,255).astype(np.uint8)).save(OUT%nm,quality=82,method=6)
def wajik(s,x,y): s.bidang([(x,y-8),(x+8,y),(x,y+8),(x-8,y)],(196,150,70),2,a=.6)
def segitiga(s,x,y): s.bidang([(x-10,y+8),(x,y-9),(x+10,y+8)],(206,160,78),2,a=.6)
def awan(s,x,y,r):
    for dx,q in((-r*1.1,.7),(0,1),(r*1.1,.75)): a=np.linspace(np.pi,-2.2*np.pi,50); R=r*q*np.linspace(1,.18,50); s.garis(np.stack([x+dx+R*np.cos(a),y-R*np.sin(a)*.8],1),(128,92,58),3)
    s.garis([(x-2.2*r,y+r*.55),(x,y+r*.72),(x+2.2*r,y+r*.55)],(128,92,58),3)
def kelapa(s,x,y,t,cond):
    u=np.linspace(0,1,14); cx=x+cond*u**1.7; cy=y-t*u; w=np.interp(u,[0,.1,1],[11,7,4.5])*t/260; s.bidang(np.concatenate([np.stack([cx-w,cy],1),np.stack([cx+w,cy],1)[::-1]]),(132,98,62),3,a=1)
    for j in range(2,13): s.garis([(cx[j]-w[j],cy[j]),(cx[j]+w[j],cy[j]+2)],INK,2)
    X,Y=cx[-1],cy[-1]
    for a in(-172,-140,-104,-72,-40,-8,18,198):
        L=t*.40; r=np.radians(a); q=np.linspace(0,1,12); px=X+np.cos(r)*L*q; py=Y+np.sin(r)*L*q+L*.62*q**2; n=np.stack([-np.gradient(py),np.gradient(px)],1); n/=np.linalg.norm(n,axis=1,keepdims=True); b=L*.13*np.sin(np.pi*np.clip(q*.92+.06,0,1))[:,None]; p=np.stack([px,py],1); s.bidang(np.concatenate([p+n*b,(p-n*b)[::-1]]),(98,118,62),2,a=1.6); s.garis(p,INK,2)
    for dx in(-7,2,9): cv2.circle(s.im,(int((X+dx)*2),int((Y+7)*2)),int(11*t/260),(150,96,48),-1,cv2.LINE_AA); cv2.circle(s.im,(int((X+dx)*2),int((Y+7)*2)),int(11*t/260),INK,3,cv2.LINE_AA)
def ombak(s,y0,y1):
    for y in np.arange(y0+16,y1-6,20):
        for x in np.arange(50+s.rng.uniform(0,60),s.w-90,s.rng.uniform(95,130)): u=np.linspace(0,1,14); s.garis(np.stack([x+u*46,y-6*np.sin(u*2*np.pi)],1),(58,104,100),3)
def pesisir(w,h,nm):
    s=Latar(w,h,21); m=h*.86; l=h*.70; k=h/1180
    awan(s,w*.17,h*.12,20); awan(s,w*.82,h*.17,22); awan(s,w*.13,h*.36,17); awan(s,w*.87,h*.42,18)
    s.bidang([(w*.05,l),(w*.22,l-h*.13),(w*.31,l-h*.205),(w*.36,l-h*.205),(w*.47,l-h*.10),(w*.60,l)],(150,128,98),4); s.bidang([(w*.46,l),(w*.62,l-h*.10),(w*.72,l-h*.155),(w*.76,l-h*.155),(w*.88,l-h*.07),(w*.97,l)],(166,144,108),4)
    for x,y,a,b in((.315,.20,-.05,.11),(.335,.19,.0,.12),(.355,.195,.055,.10),(.725,.15,-.04,.09),(.75,.15,.03,.08)): s.garis([(w*x,l-h*y),(w*(x+a*.5),l-h*(y-b*.5)),(w*(x+a),l-h*(y-b))],(96,76,56),3)
    s.bidang([(20,l),(w-20,l),(w-20,m+20),(20,m+20)],(132,170,150),4,a=1); ombak(s,l,m)
    s.bidang([(20,m+h*.012),(w*.25,m-h*.012),(w*.5,m+h*.004),(w*.75,m-h*.014),(w-20,m+h*.008),(w-20,h-20),(20,h-20)],(206,176,116),4)
    for x in np.linspace(.08,.92,15): y=m+h*(.05+.05*s.rng.uniform()); s.garis([(w*x-9,y),(w*x,y+3),(w*x+9,y)],(150,116,70),3)
    kelapa(s,w*.115,m+h*.045,520*k*min(1,w/h*1.25),w*.035); kelapa(s,w*.90,m+h*.05,440*k*min(1,w/h*1.25),-w*.03); s.bingkai((126,52,40),(196,150,70),wajik); s.simpan(nm)
def menara(s,x,y,b,t):      # menara candi berbentuk kuncup teratai, bertingkat
    s.bidang([(x-b*.62,y),(x-b*.62,y-t*.30),(x+b*.62,y-t*.30),(x+b*.62,y)],(158,140,108),4); n=8
    for i in range(n):
        u=i/n; v=(i+1)/n; W=lambda q:b*.60*(1-q**2.1)**.8+b*.03; y0=y-t*(.30+.62*u); y1=y-t*(.30+.62*v)+2; s.bidang([(x-W(u),y0),(x-W(u)*.97-3,y0-(y0-y1)*.35),(x-W(v),y1),(x+W(v),y1),(x+W(u)*.97+3,y0-(y0-y1)*.35),(x+W(u),y0)],(168-6*(i%2),150-6*(i%2),116),3,a=1.2)
    s.bidang([(x-b*.06,y-t*.92),(x,y-t),(x+b*.06,y-t*.92)],(158,140,108),3,a=.6); s.bidang([(x-b*.17,y),(x-b*.17,y-t*.17),(x,y-t*.235),(x+b*.17,y-t*.17),(x+b*.17,y)],(84,66,50),3,a=1)
    for q in(.255,.285): s.garis([(x-b*.62,y-t*q),(x+b*.62,y-t*q)],INK,2)
def teratai(s,x,y,r):
    s.garis([(x,y+r*3.2),(x+r*.2,y+r)],(70,88,48),6)
    for a in(-64,64,-34,34,0): c=np.radians(a-90); d=np.array([np.cos(c),np.sin(c)]); n=np.array([-d[1],d[0]]); p=np.array([x,y+r*.9]); s.bidang([p,p+d*r*.9+n*r*.38,p+d*r*1.75,p+d*r*.9-n*r*.38],(202,128,116),3,a=1)
def candi(w,h,nm):
    s=Latar(w,h,12); g=h*.70; m=h*.80; awan(s,w*.17,h*.13,20); awan(s,w*.83,h*.11,22); awan(s,w*.12,h*.33,16); awan(s,w*.88,h*.31,17); b=w*.19; T=h*.36
    for x in np.linspace(.07,.93,13): r=w*.055; a=np.linspace(np.pi,2*np.pi,12); s.bidang(np.stack([w*x+r*np.cos(a),g+4+r*1.25*np.sin(a)],1),(120,134,78),3)
    for x,q in((.16,.60),(.84,.60),(.32,.78),(.68,.78),(.50,1.)): menara(s,w*x,g-h*.02,b*(.6+.4*q),T*q)
    s.bidang([(w*.05,g-h*.045),(w*.95,g-h*.045),(w*.95,g+h*.012),(w*.05,g+h*.012)],(172,152,116),4)
    for x in np.linspace(.07,.93,30): s.bidang([(w*x-5,g+h*.004),(w*x-5,g-h*.034),(w*x+5,g-h*.034),(w*x+5,g+h*.004)],(92,72,54),2,a=.4)
    s.bidang([(20,g+h*.012),(w-20,g+h*.012),(w-20,m),(20,m)],(134,166,146),4,a=1); ombak(s,g+h*.012,m)
    s.bidang([(20,m+h*.006),(w*.3,m-h*.008),(w*.65,m+h*.006),(w-20,m-h*.004),(w-20,h-20),(20,h-20)],(126,132,74),4)
    for x,q in((.08,1.),(.155,.8),(.92,1.),(.845,.8)): teratai(s,w*x,m-h*.045*q,h*.017*q+4)
    s.bingkai((112,60,38),(196,150,70),segitiga); s.simpan(nm)
def bambu(s,x,y,t,cond):
    for j,(dx,q) in enumerate(((-16,.82),(0,1.),(15,.72))):
        u=np.linspace(0,1,10); cx=x+dx+cond*q*u**2.2; cy=y-t*q*u; w=np.interp(u,[0,1],[5,2.4])*t/300; s.bidang(np.concatenate([np.stack([cx-w,cy],1),np.stack([cx+w,cy],1)[::-1]]),(134,146,78),2,a=.6)
        for i in range(1,9): s.garis([(cx[i]-w[i],cy[i]),(cx[i]+w[i],cy[i])],INK,2)
        for i in range(4,10):
            for g in(-1,1): a=np.radians(-20+g*(38+7*i)+90); L=t*.105; d=np.array([np.cos(a)*g*g,abs(np.sin(a))*.35+.25]); d[0]=g*abs(d[0])+g*.45; d/=np.hypot(*d); n=np.array([-d[1],d[0]]); o=np.array([cx[i],cy[i]]); s.bidang([o,o+d*L*.45+n*L*.11,o+d*L,o+d*L*.45-n*L*.11],(100,122,62),2,a=.5)
def perbukitan(w,h,nm):
    s=Latar(w,h,33); l=h*.70; m=h*.86; awan(s,w*.18,h*.13,20); awan(s,w*.80,h*.10,21); awan(s,w*.12,h*.31,16); awan(s,w*.86,h*.30,17); x=np.linspace(0,1,60)
    for y0,A,f,c in((.52,.085,(1.3,2.9),(150,150,112)),(.60,.060,(1.8,.6),(128,140,88)),(.675,.040,(2.3,4.1),(112,130,72))):
        y=h*(y0-A*np.sin(x*f[0]*2*np.pi+f[1])-A*.35*np.sin(x*f[0]*5*np.pi+f[1]*2)); s.bidang(np.concatenate([np.stack([20+x*(w-40),y],1),[(w-20,m),(20,m)]]),c,4,a=1.4)
        for j in range(5,57,9): s.garis([(20+x[j]*(w-40),y[j]+h*.012),(20+x[j]*(w-40)+w*.012,y[j]+h*.034),(20+x[j]*(w-40)+w*.006,y[j]+h*.052)],(84,92,54),2)
    c=lambda v:w*(.52+.10*np.sin(v*5.2)*(1-v*.3)); v=np.linspace(0,1,24); y=h*(.655+.215*v); b=w*(.010+.085*v**1.5); s.bidang(np.concatenate([np.stack([c(v)-b,y],1),np.stack([c(v)+b,y],1)[::-1]]),(132,170,150),4,a=1)      # sungai di lembah
    for q in(.45,.62,.78,.90): u=np.linspace(0,1,14); s.garis(np.stack([c(q)-20+u*40,h*(.655+.215*q)-5*np.sin(u*2*np.pi)],1),(58,104,100),3)
    for sg,x0 in((-1,.04),(1,.96)):      # petak sawah bertingkat di kedua tepi
        for k in range(4): r=w*(.30-.055*k); a=np.linspace(0,1,16); yb=h*(.842-.030*k); s.bidang(np.concatenate([np.stack([w*x0-sg*r*a,yb-h*.016*np.sqrt(1-a**2)],1),[(w*x0-sg*r,yb+h*.026),(w*x0,yb+h*.026)]]),((156,160,84),(140,150,76))[k%2],3,a=1)
    s.bidang([(20,m+h*.004),(w*.3,m-h*.008),(w*.65,m+h*.006),(w-20,m-h*.004),(w-20,h-20),(20,h-20)],(122,130,70),4)
    for q in np.linspace(.08,.92,13): y=m+h*(.03+.06*s.rng.uniform()); [s.garis([(w*q+d,y),(w*q+d*1.7,y-9)],(82,92,46),3) for d in(-4,0,4)]
    k=h/1180*min(1,w/h*1.25); bambu(s,w*.105,m+h*.035,430*k,w*.05); bambu(s,w*.90,m+h*.04,370*k,-w*.045); s.bingkai((70,58,40),(196,150,70),wajik); s.simpan(nm)
def stupa(s,x,y,b,t):      # stupa emas: undakan, genta, cincin, dan payung di puncak
    E=(208,166,78)
    for i in range(3): W=b*(1-.16*i); s.bidang([(x-W,y-t*.07*i),(x-W,y-t*.07*(i+1)),(x+W,y-t*.07*(i+1)),(x+W,y-t*.07*i)],(222,206,166),3,a=1)
    u=np.linspace(0,1,18); r=b*np.interp(u,[0,.12,.35,.62,.82,1],[.60,.56,.42,.27,.12,.05]); yy=y-t*(.21+.60*u); s.bidang(np.concatenate([np.stack([x-r,yy],1),np.stack([x+r,yy],1)[::-1]]),E,4,a=1)
    for i in(2,3,8,9,10,11,12,13,14): s.garis([(x-r[i],yy[i]),(x,yy[i]+3),(x+r[i],yy[i])],INK,2)
    s.bidang([(x-b*.10,y-t*.81),(x-b*.055,y-t*.87),(x+b*.055,y-t*.87),(x+b*.10,y-t*.81)],E,3,a=.5); s.garis([(x,y-t*.87),(x,y-t)],INK,4); s.bidang([(x,y-t*.985),(x+b*.12,y-t*.965),(x,y-t*.945)],(150,62,44),2,a=.4)
def pagoda(w,h,nm):
    s=Latar(w,h,44); g=h*.72; m=h*.83; awan(s,w*.17,h*.12,20); awan(s,w*.84,h*.14,22); awan(s,w*.13,h*.33,16); awan(s,w*.88,h*.35,17); x=np.linspace(0,1,40); y=h*(.60-.030*np.sin(x*9+1)-.022*np.sin(x*4+2)); s.bidang(np.concatenate([np.stack([20+x*(w-40),y],1),[(w-20,g),(20,g)]]),(142,146,104),3)
    for q in np.linspace(.06,.94,12): r=w*.05; a=np.linspace(np.pi,2*np.pi,12); s.bidang(np.stack([w*q+r*np.cos(a),g+r*1.1*np.sin(a)],1),(116,130,74),3)
    for q,b,t in((.15,.085,.24),(.85,.085,.24),(.31,.105,.32),(.69,.105,.32),(.50,.150,.46)): stupa(s,w*q,g-h*.012,w*b,h*t)
    s.bidang([(w*.04,g-h*.030),(w*.96,g-h*.030),(w*.96,g+h*.012),(w*.04,g+h*.012)],(170,84,60),4)
    for q in np.linspace(.055,.945,34): s.bidang([(w*q-7,g-h*.030),(w*q-7,g-h*.042),(w*q+7,g-h*.042),(w*q+7,g-h*.030)],(170,84,60),2,a=.4)
    s.bidang([(20,g+h*.012),(w-20,g+h*.012),(w-20,m),(20,m)],(134,166,146),4,a=1); ombak(s,g+h*.012,m); s.bidang([(20,m+h*.006),(w*.3,m-h*.008),(w*.65,m+h*.006),(w-20,m-h*.004),(w-20,h-20),(20,h-20)],(140,134,80),4)
    for q,r in((.08,1.),(.155,.8),(.92,1.),(.845,.8)): teratai(s,w*q,m-h*.045*r,h*.017*r+4)
    s.bingkai((122,44,40),(204,160,74),segitiga); s.simpan(nm)
import sys
for f,nm in((pesisir,'coast'),(candi,'angkor'),(perbukitan,'hills'),(pagoda,'pagoda')):
    if len(sys.argv)<2 or nm in sys.argv[1:]: f(940,1180,nm); f(700,700,nm+'_mobile')
