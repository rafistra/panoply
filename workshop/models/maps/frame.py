# Bingkai gambar tangan per budaya: tinta goyah dan sapuan cat yang sama dengan petanya.
import sys,math,numpy as np,cv2,cairocffi as C
from PIL import Image
src=open('/home/claude/rd/hand_drawn_map.py').read().split('def ras(')[0];exec(src)
class Lembar(Peta):
    def __init__(s,w,h,sd):
        s.w,s.h=w,h;s.q=np.random.default_rng(sd);s.sd=sd;P=70;s.P=P
        s.gx,s.gy=[medan(h+2*P,w+2*P,a,sd+b)*.55 for a,b in((16,1),(16,2))];s.g2=[medan(h+2*P,w+2*P,5,sd+b)*.22 for b in(3,4)]
        s.I=None;s.lap()
        H,W=h*K,w*K;s.n1,s.n2,s.n3,s.n4=[derau(H,W,a*K,sd+30+i) for i,a in enumerate((170,60,16,4.5))]
        ku=derau(H//6,W,30,sd+40);s.ku=cv2.resize(ku,(W,H),interpolation=cv2.INTER_CUBIC)
        B=np.array([233,217,176],np.float32);s.I=np.repeat(np.repeat(B[None,None],H,0),W,1)*(1-.05*hl(.45,1,s.n1))[...,None]
    def lap(s):
        s.su=C.ImageSurface(C.FORMAT_ARGB32,s.w*K,s.h*K);s.c=C.Context(s.su);s.c.scale(K,K);s.c.set_line_cap(C.LINE_CAP_ROUND);s.c.set_line_join(C.LINE_JOIN_ROUND);s.c.set_antialias(C.ANTIALIAS_BEST)
    def ambil(s):
        a=np.frombuffer(s.su.get_data(),np.uint8).reshape(s.h*K,s.w*K,4).astype(np.float32);return a
    def tinta(s,k=.85):
        a=s.ambil();al=a[...,3:]/255*(k+(1-k)*s.n4[...,None]);rgb=a[...,2::-1]/np.maximum(a[...,3:],1)*255;s.I=s.I*(1-al)+rgb*al;s.lap()
    def cat(s,warna,pekat=1.,tepi=.16,bl=.45):   # isi topeng yang baru digambar (alfa) dengan cat berbercak
        A=s.ambil()[...,3]/255;s.lap();j=cv2.distanceTransform((A>.5).astype(np.uint8),cv2.DIST_L2,3)/K
        w=np.array(warna,np.float32);d=(1-bl*.5)+bl*(.55*s.n2+.25*s.n3+.2*s.ku);d=d+tepi*np.exp(-j/2.2)+.05*(s.n4-.5)
        kertas=np.array([233,217,176],np.float32);t=np.log(np.maximum(w,6)/kertas);C_=kertas*np.exp(t*(d*pekat)[...,None]);al=np.clip(A*1.0,0,1)[...,None];s.I=s.I*(1-al)+C_*al
    def poli(s,p,w=(0,0,0,1)):s.isi(p,w)
    def kotak(s,x0,y0,x1,y1):p=s.goyah(s.rapat([(x0,y0),(x1,y0),(x1,y1),(x0,y1)],3,True));return p
    def simpan(s,nm,q=80):
        I=s.I+np.random.default_rng(1).normal(0,1.2,(s.h*K,s.w*K,1));Image.fromarray(np.clip(I,0,255).astype(np.uint8)).save(f'/home/claude/rd/u/{nm}.webp',quality=q,method=6)
VERM,BIR,EMAS,HIJ,TINTA=(160,48,32),(38,82,108),(205,165,78),(100,122,72),(43,32,24)
def lingk(x,y,r,n=20,a0=0,g=0,q=None):return [(x+math.cos(a0+t)*r*(1+(q.normal(0,g) if q is not None and g else 0)),y+math.sin(a0+t)*r) for t in np.linspace(0,6.2832,n)]
def pinggir(L,lb,w1,w2,b2=8):   # dua jalur bingkai: luar w1, dalam w2; kembalikan kotak dalam
    w,h=L.w,L.h;m=3;L.poli(L.kotak(m,m,w-m,h-m));L.cat(w1);L.poli(L.kotak(m+lb,m+lb,w-m-lb,h-m-lb));L.cat(w2);z=m+lb+b2;return z
def garispinggir(L,*T):
    for t,tb in T:p=L.kotak(t,t,L.w-t,L.h-t);L.pena(p,tb,.93,ujung=False,ragam=.45)
def bukit(L,z,y0,amp,sd,warna,rumput=True,tw=(.23,.29,.16)):
    q=np.random.default_rng(sd);X=np.linspace(z,L.w-z,60);f=q.uniform(0,6,3);Y=y0+amp*(np.sin(X/L.w*5+f[0])*.6+np.sin(X/L.w*11+f[1])*.3);p=list(zip(X,Y));L.poli(p+[(L.w-z,L.h-z),(z,L.h-z)]);L.cat(warna,bl=.7);L.garis(p,1.2,.85,j=.6)
    if rumput:
        for _ in range(int((L.w-2*z)*(L.h-z-y0)/1500)):
            x,y=q.uniform(z+8,L.w-z-8),q.uniform(min(y0+amp+6,L.h-z-6),L.h-z-5)
            for k in(-1,0,1):L.garis([(x+k*1.5,y),(x+k*3.4,y-5-2*(k==0))],.75,.6,tw,j=.1)
def eropa(w,h,nm,sd=3,tanah=None,bk=True):
    L=Lembar(w,h,sd);z=pinggir(L,11,VERM,EMAS,8);L.poli(L.kotak(z,z,w-z,h-z));L.cat(BIR,bl=.6);q=L.q
    u=31;cat=[]   # belah ketupat, digambar satu-satu
    for i in range(-int(h/u)-2,int(w/u)+int(h/u)+3):
        for s_ in(1,-1):
            x0=i*u*2 if s_==1 else i*u*2;p=[];
            for y in np.arange(z,h-z+1,6):
                x=x0+s_*(y-z);
                if z<x<w-z:p.append((x,y))
            if len(p)>2:L.garis(L.goyah(p),.95,.55,(.62,.74,.76),j=.5)
    for i in range(int(w/u)+2):
        for j in range(int(h/u)+2):
            x,y=i*u,z+j*u
            if not(z+7<x<w-z-7 and z+7<y<h-z-7):continue
            if (i+j)%2==0:r=3.1*q.uniform(.85,1.15);L.isi(lingk(x+q.normal(0,.6),y+q.normal(0,.6),r,12),(.70,.24,.15,.95));L.garis(lingk(x,y,r,12),.6,.6,j=.2)
            else:
                a=q.normal(0,.09);
                for d in(math.pi/4,-math.pi/4):L.garis([(x-math.cos(d+a)*7,y-math.sin(d+a)*7),(x+math.cos(d+a)*7,y+math.sin(d+a)*7)],2.1,.95,(.85,.70,.36),j=.25)
    L.tinta(.75);tn=tanah or .845;bukit(L,z,h*tn,7,sd+1,HIJ);L.tinta()
    # sulur daun di jalur merah
    def sulur(a,b,sisi):
        n=int(math.hypot(b[0]-a[0],b[1]-a[1])/24);dx,dy=(b[0]-a[0])/n,(b[1]-a[1])/n;l=math.hypot(dx,dy);nx,ny=-dy/l,dx/l;p=[(a[0]+dx*t+nx*math.sin(t*math.pi)*2.4,a[1]+dy*t+ny*math.sin(t*math.pi)*2.4) for t in np.linspace(0,n,n*6)];L.garis(p,1.,.9,(.90,.80,.55),j=.2)
        for t in range(n):
            c=(a[0]+dx*(t+.5),a[1]+dy*(t+.5));g=1 if t%2 else -1;L.isi(lingk(c[0]-nx*g*2.2,c[1]-ny*g*2.2,1.9,9),(.90,.78,.48,.95))
    o=8.5;sulur((20,o),(w-20,o),1);sulur((20,h-o),(w-20,h-o),1);sulur((o,20),(o,h-20),1);sulur((w-o,20),(w-o,h-20),1)
    for x,y in((o,o),(w-o,o),(o,h-o),(w-o,h-o)):L.isi(lingk(x,y,7.5,16),(.85,.69,.33,1));L.garis(lingk(x,y,7.5,18),1.1,.9,j=.4);L.isi(lingk(x,y,3,12),(.16,.33,.43,1))
    garispinggir(L,(3,1.9),(14,1.2),(z,1.3));L.tinta();L.simpan(nm)
def jepang(w,h,nm,sd=5):   # pita awan emas gaya gulungan bergambar, dasar pucat, pinus
    L=Lembar(w,h,sd);z=pinggir(L,12,(38,58,84),(176,142,70),3);L.poli(L.kotak(z,z,w-z,h-z));L.cat((214,196,148),bl=.5);q=L.q
    def awan(x0,x1,y,t):   # suyari-gasumi: pita berujung bulat, bertumpuk
        L.c.new_path();r=t/2;p=[];
        for a in np.linspace(-math.pi/2,math.pi/2,10):p.append((x1+math.cos(a)*r,y+math.sin(a)*r))
        for a in np.linspace(math.pi/2,3*math.pi/2,10):p.append((x0+math.cos(a)*r,y+math.sin(a)*r))
        return L.goyah(L.rapat(p,3,True))
    bukit(L,z,h*.86,5,sd+1,(150,146,92),tw=(.28,.30,.16));L.tinta()
    # pinus
    def pinus(x,y,s):
        t=[(x,y),(x+4*s,y-30*s),(x-6*s,y-62*s),(x+5*s,y-98*s),(x-2*s,y-130*s)];
        for k in range(3):L.garis([(a+k*1.6*s,b) for a,b in t],3.4*s,.9,(.36,.24,.15),j=1.)
        for cx,cy,r in((x-26*s,y-66*s,26*s),(x+30*s,y-84*s,28*s),(x-16*s,y-112*s,24*s),(x+8*s,y-138*s,30*s)):
            L.garis([(x,cy+8*s),(cx,cy+3*s)],2.2*s,.85,(.36,.24,.15))
            p=[(cx+math.cos(a)*r*(1+.09*math.sin(a*7)),cy-abs(math.sin(a))*r*.42 if math.sin(a)<0 else cy+math.sin(a)*r*.12) for a in np.linspace(0,6.28,40)];L.isi(p,(.27,.39,.25,.97));L.garis(p,1.,.85,j=.4)
            for a in np.linspace(-2.9,-.25,int(9)):L.garis([(cx+math.cos(a)*r*.35,cy-2*s+math.sin(a)*r*.06),(cx+math.cos(a)*r*.86,cy+math.sin(a)*r*.34)],.7,.55,(.75,.78,.50),j=.1)
    pinus(z+w*.13,h*.875,w/470*1.35);pinus(w-z-w*.10,h*.88,w/470*.95);L.tinta()
    Y=h/590
    for grup in([( -20,w*.44,58*Y,30),(w*.10,w*.66,84*Y,24),(-20,w*.28,108*Y,22)],[(w*.62,w+20,176*Y,28),(w*.78,w+20,200*Y,22)],[(-20,w*.20,318*Y,26),(-20,w*.33,342*Y,22)],[(w*.72,w+20,392*Y,26),(w*.58,w+20,415*Y,20)]):
        P_=[awan(a,b,y,t*max(Y,.8)) for a,b,y,t in grup];
        L.c.save();L.c.rectangle(z,z,w-2*z,h-2*z);L.c.clip()
        for p in P_:L.poli(p)
        L.c.restore();L.cat((212,168,72),pekat=1.05,bl=.55)
        L.c.save();L.c.rectangle(z,z,w-2*z,h-2*z);L.c.clip()
        for p in P_:L.pena(p,1.,.75,(.45,.30,.12),ujung=False)
        for _ in range(30):
            a,b,y,t=grup[q.integers(len(grup))];x=q.uniform(max(a,z),min(b,w-z));u=q.uniform(1.,2.4);yy=y+q.uniform(-.36,.36)*t;L.isi([(x,yy),(x+u,yy+.4),(x+u*.9,yy+u),(x-.2,yy+u*.8)],(.95,.86,.60,.8))
        L.c.restore();L.tinta()
    # tepi: gelombang seigaiha di jalur biru
    r=7.
    def busur(cx,cy,m):
        for rr in(r,r*.62):L.garis([(cx+math.cos(a)*rr*m[0]-math.sin(a)*rr*m[1],cy+math.cos(a)*rr*m[1]*1.-math.sin(a)*rr*m[0]) for a in np.linspace(0,math.pi,9)],.85,.85,(.86,.80,.62),j=.15)
    for x in np.arange(3+r,w-6,2*r):busur(x,13.6,(1,0));busur(x,h-4.4,(1,0))
    for y in np.arange(18+r,h-16,2*r*.62):busur(9.4,y,(.85,0));busur(w-9.4,y,(.85,0))
    garispinggir(L,(3,1.9),(15,1.2),(z,1.2));L.tinta();L.simpan(nm)
def majapahit(w,h,nm,sd=8):   # bata merah, surya bersinar, awan ikal, sulur
    L=Lembar(w,h,sd);z=pinggir(L,16,(158,74,46),(196,154,84),6);L.poli(L.kotak(z,z,w-z,h-z));L.cat((203,178,128),bl=.6);q=L.q
    # bata
    b=16
    for k,(x0,y0,x1,y1) in enumerate(((3,3,w-3,19),(3,h-19,w-3,h-3),(3,19,19,h-19),(w-19,19,w-3,h-19))):
        hor=k<2;n=int((x1-x0 if hor else y1-y0)/26);L.garis([(x0,(y0+y1)/2),(x1,(y0+y1)/2)] if hor else [((x0+x1)/2,y0),((x0+x1)/2,y1)],.9,.55,(.30,.13,.08))
        for i in range(n+1):
            for s_ in(0,1):
                if hor:x=x0+(i+.5*s_)*26;L.garis([(x,y0+s_*8),(x,y0+s_*8+8)],.9,.55,(.30,.13,.08),j=.1) if x<x1 else 0
                else:y=y0+(i+.5*s_)*26;L.garis([(x0+s_*8,y),(x0+s_*8+8,y)],.9,.55,(.30,.13,.08),j=.1) if y<y1 else 0
    L.tinta()
    # surya: cincin dengan delapan sinar besar
    cx,cy,R=w/2,h*.33,min(w,h)*.40
    for i in range(16):
        a=i*math.pi/8;l=R*(1. if i%2==0 else .84);wd=.13 if i%2==0 else .09;p=[(cx+math.cos(a-wd)*R*.62,cy+math.sin(a-wd)*R*.62),(cx+math.cos(a)*l,cy+math.sin(a)*l),(cx+math.cos(a+wd)*R*.62,cy+math.sin(a+wd)*R*.62)];L.poli(p)
    L.cat((186,120,56),pekat=.9)
    for i in range(16):
        a=i*math.pi/8;l=R*(1. if i%2==0 else .84);wd=.13 if i%2==0 else .09;p=[(cx+math.cos(a-wd)*R*.62,cy+math.sin(a-wd)*R*.62),(cx+math.cos(a)*l,cy+math.sin(a)*l),(cx+math.cos(a+wd)*R*.62,cy+math.sin(a+wd)*R*.62)];L.garis(p,1.1,.8,(.32,.15,.08),j=.4);L.garis([(cx+math.cos(a)*R*.62,cy+math.sin(a)*R*.62),(cx+math.cos(a)*l*.92,cy+math.sin(a)*l*.92)],.7,.6,(.32,.15,.08),j=.2)
    L.tinta()
    L.poli(lingk(cx,cy,R*.62,60));L.cat((168,82,48),pekat=.95);L.poli(lingk(cx,cy,R*.52,60));L.cat((212,178,116))
    for rr,t in((.62,1.4),(.57,.8),(.52,1.2)):L.garis(lingk(cx,cy,R*rr,70),t,.85,(.28,.13,.07),j=.7)
    for i in range(32):a=i*math.pi/16;L.isi(lingk(cx+math.cos(a)*R*.57,cy+math.sin(a)*R*.57,1.7,8),(.93,.82,.56,.95))
    L.tinta()
    # awan ikal seperti relief candi
    def ikal(x,y,s,m):
        for k,(dx,dy,r) in enumerate(((0,0,15),(19*m,5,11),(-16*m,7,9))):
            t=np.linspace(0,3.6*math.pi,46);rr=r*s*(1-t/(4.1*math.pi));p=[(x+dx*s+math.cos(a*m+math.pi)*b,y+dy*s-math.sin(a)*b) for a,b in zip(t,rr)];L.garis(p,1.5,.75,(.45,.24,.13),j=.4)
        L.garis([(x-34*m*s,y+17*s),(x-10*m*s,y+15*s),(x+16*m*s,y+18*s),(x+38*m*s,y+13*s)],1.4,.7,(.45,.24,.13))
    S=w/470
    for x,y,s,m in((.14,.10,1.,1),(.87,.12,.95,-1),(.10,.56,.9,1),(.90,.52,1.,-1),(.13,.72,1.1,-1),(.88,.74,1.,1)):ikal(w*x,h*y,s*S*1.05,m)
    L.tinta();bukit(L,z,h*.86,6,sd+1,(128,120,72),tw=(.30,.28,.14));L.tinta();garispinggir(L,(3,1.9),(19,1.3),(z,1.2));L.tinta();L.simpan(nm)
def mamluk(w,h,nm,sd=11):   # jalinan bintang delapan
    L=Lembar(w,h,sd);z=pinggir(L,12,(34,70,96),(203,162,74),5);L.poli(L.kotak(z,z,w-z,h-z));L.cat((36,78,92),bl=.6);q=L.q;u=58*w/470
    def bintang(x,y,r):return [(x+math.cos(i*math.pi/8+math.pi/8)*(r if i%2 else r*.765),y+math.sin(i*math.pi/8+math.pi/8)*(r if i%2 else r*.765)) for i in range(17)]
    L.c.save();L.c.rectangle(z,z,w-2*z,h-2*z);L.c.clip();nx,ny=int(w/u)+2,int(h/u)+2;ox=(w-(nx-2)*u)/2-u/2
    pt=[(ox+i*u,z+j*u) for i in range(nx+1) for j in range(ny+1)]
    for x,y in pt:L.isi(bintang(x,y,u*.40),(.79,.61,.27,.95));L.isi(bintang(x,y,u*.27),(.55,.17,.11,.96));L.isi(lingk(x,y,u*.085,12),(.90,.80,.55,1))
    for x,y in pt:
        L.garis(bintang(x,y,u*.40),1.2,.85,j=.3);L.garis(bintang(x,y,u*.27),.8,.7,j=.2)
        for d in range(4):a=d*math.pi/2;L.garis([(x+math.cos(a)*u*.37,y+math.sin(a)*u*.37),(x+math.cos(a)*u*.63,y+math.sin(a)*u*.63)],2.2,.9,(.83,.68,.36),j=.1)
        c=(x+u/2,y+u/2);p=[(c[0]+math.cos(a)*u*.17,c[1]+math.sin(a)*u*.17) for a in np.linspace(0,2*math.pi,5)];L.garis(p,1.5,.9,(.83,.68,.36),j=.2);L.isi(lingk(*c,u*.05,9),(.90,.80,.55,1))
    L.c.restore();L.tinta(.75);bukit(L,z,h*.86,5,sd+1,(196,164,104),rumput=False)
    for _ in range(int(w/40)):x,y=q.uniform(z+20,w-z-20),q.uniform(h*.90,h-z-6);L.garis([(x-12,y),(x-4,y-3),(x+4,y-3.5),(x+13,y+1)],.8,.5,(.42,.27,.13))
    for x in np.arange(14,w-8,15):
        for y in(9.2,h-9.2):L.garis([(x-5,y),(x,y-3.6),(x+5,y),(x,y+3.6),(x-5,y)],1.,.9,(.86,.72,.42),j=.15)
    for y in np.arange(24,h-20,15):
        for x in(9.2,w-9.2):L.garis([(x,y-5),(x-3.6,y),(x,y+5),(x+3.6,y),(x,y-5)],1.,.9,(.86,.72,.42),j=.15)
    garispinggir(L,(3,1.9),(15,1.2),(z,1.2));L.tinta();L.simpan(nm)
def kemah(w,h,nm,sd=61):   # lapangan dengan tenda untuk pandangan dari dalam helm
    L=Lembar(w,h,sd);q=L.q;L.poli([(0,0),(w,0),(w,h),(0,h)]);L.cat((196,206,190),bl=.6)
    for y0,wr,a in((h*.50,(128,146,104),14),(h*.60,(120,136,80),9)):
        X=np.linspace(0,w,70);p=[(x,y0+a*math.sin(x/170+y0)+a*.5*math.sin(x/61)) for x in X];L.poli(p+[(w,h),(0,h)]);L.cat(wr,bl=.7);L.garis(p,1.1,.8,j=.5)
    L.tinta()
    for _ in range(46):
        x,y=q.uniform(0,w),h*.50+q.uniform(-2,34);u=q.uniform(20,34);L.isi([(x,y-u*1.5),(x+u*.38,y),(x-u*.38,y)],(.30,.40,.27,.9));L.garis([(x-u*.38,y),(x,y-u*1.5),(x+u*.38,y),(x-u*.38,y)],1.,.8,j=.3)
    L.tinta()
    for x,y,s,wr in((w*.16,h*.70,1.25,(160,48,32)),(w*.80,h*.72,1.4,(38,82,108)),(w*.33,h*.64,.8,(205,165,78)),(w*.66,h*.63,.75,(160,48,32))):
        b=lambda *z:[(x+a*s,y+c*s) for a,c in z]
        p=b((-62,0),(-54,-52),(54,-52),(62,0));L.poli(p);L.cat((226,210,172));a=b((-66,-48),(0,-112),(66,-48),(40,-40),(20,-47),(0,-40),(-20,-47),(-40,-40));L.poli(a);L.cat(wr)
        L.garis(p,1.3,.9);L.garis(a+a[:1],1.4,.92);L.isi(b((-10,0),(0,-44),(12,0)),(.25,.19,.14,.85));L.garis(b((0,-112),(0,-132)),1.4,.9);L.isi(b((0,-132),(26,-126),(0,-119)),(*[v/255 for v in wr],.95));L.garis(b((0,-132),(26,-126),(0,-119)),.9,.9);L.tinta()
    L.simpan(nm)
def mongol(w,h,nm,sd=131):   # padang rumput, bukit berlapis, ger, awan ikal, tepi pola kunci
    L=Lembar(w,h,sd);z=pinggir(L,13,(150,52,36),(203,162,74),5);L.poli(L.kotak(z,z,w-z,h-z));L.cat((196,206,190),bl=.6);q=L.q;S=min(w/470,h/590)**.8
    def lereng(y0,a,wr,f):
        X=np.linspace(z,w-z,70);p=[(x,y0+a*(math.sin(x/w*7+f)*.6+math.sin(x/w*15+f*2)*.25)) for x in X];L.poli(p+[(w-z,h-z),(z,h-z)]);L.cat(wr,bl=.6);L.garis(p,1.2,.8,j=.6)
    lereng(h*.60,h*.045,(150,160,142),.6);lereng(h*.68,h*.035,(150,152,104),2.4);lereng(h*.76,h*.022,(158,150,88),4.4);L.tinta()
    def ger(x,y,u):   # tenda bulat berlapis kempa
        b=lambda *P:[(x+a*u,y+c*u) for a,c in P];L.poli(b((-40,0),(-40,-30),(40,-30),(40,0)));L.cat((232,220,190));a=b((-44,-29),(-30,-44),(-9,-55),(9,-55),(30,-44),(44,-29));L.poli(a);L.cat((222,206,168))
        L.garis(b((-40,0),(-40,-30),(40,-30),(40,0),(-40,0)),1.2,.9);L.garis(a+a[:1],1.3,.9)
        for k in(-20,-7,7,20):L.garis(b((k*1.25,-30),(k*.38,-54)),.8,.6,j=.2)
        L.garis(b((-40,-18),(40,-18)),.9,.7,(.55,.20,.13));L.isi(b((-8,0),(-8,-24),(8,-24),(8,0)),(.62,.20,.13,.95));L.garis(b((-8,0),(-8,-24),(8,-24),(8,0)),.9,.9)
        L.isi(b((-8,-55),(0,-60),(8,-55)),(.30,.24,.18,.9));L.tinta()
    ger(w*.20,h*.755,S*1.05);ger(w*.83,h*.735,S*.85);ger(w*.68,h*.715,S*.55)
    def awan(x,y,u,m):   # awan ikal gaya Asia Timur
        for dx,dy,r in((0,0,13),(17,4,10),(-16,5,9),(31,9,6)):
            t=np.linspace(0,3.3*math.pi,40);rr=r*u*(1-t/(3.9*math.pi));L.garis([(x+dx*u*m+math.cos(a*m+math.pi)*b,y+dy*u-math.sin(a)*b) for a,b in zip(t,rr)],1.5,.8,(.62,.30,.20),j=.3)
        L.garis([(x-34*m*u,y+15*u),(x,y+17*u),(x+34*m*u,y+15*u),(x+60*m*u,y+19*u)],1.4,.7,(.62,.30,.20))
    W=w/470
    for x,y,u,m in((.16,.12,1.2,1),(.80,.09,1.,-1),(.88,.30,1.1,-1),(.12,.36,.9,1),(.55,.18,.8,1)):awan(w*x,h*y,u*W,m)
    L.tinta();bukit(L,z,h*.86,5,sd+1,(140,138,74),tw=(.30,.31,.15));L.tinta()
    e=(.90,.78,.48);u=6.2   # pola kunci di jalur merah
    def kunci(x,y,dx,dy):
        P=[(0,1),(0,-1),(1.6,-1),(1.6,.45),(.8,.45),(.8,-.3)];nx,ny=-dy,dx;L.garis([(x+(a*dx+b*nx)*u*.62*1.35,y+(a*dy+b*ny)*u*.62*1.35) for a,b in P],1.05,.9,e,j=.08)
    for x in np.arange(20,w-24,15):kunci(x,9.6,1,0);kunci(x,h-9.6,1,0)
    for y in np.arange(22,h-26,15):kunci(9.6,y,0,1);kunci(w-9.6,y,0,1)
    garispinggir(L,(3,1.9),(16,1.2),(z,1.2));L.tinta();L.simpan(nm)
if __name__=='__main__':
    if 'uji3' in sys.argv:
        jepang(620,500,'background_japan_battle',sd=45);jepang(350,330,'background_japan_battle_mobile',sd=55);mongol(470,590,'background_mongol');mongol(350,350,'background_mongol_mobile',sd=133);sys.exit()
    if 'hp' in sys.argv:
        eropa(350,350,'background_europe_mobile',sd=13,tanah=.85);jepang(350,350,'background_japan_mobile',sd=15);majapahit(350,350,'background_majapahit_mobile',sd=18);mamluk(350,350,'background_mamluk_mobile',sd=21);eropa(171,250,'background_mini',sd=83,tanah=.85);sys.exit()
    if 'baru' not in sys.argv:
        eropa(470,590,'background_europe');eropa(350,396,'background_europe_mobile',sd=13,tanah=.86);eropa(760,520,'background_wide',sd=23,tanah=.80);eropa(350,300,'background_wide_mobile',sd=33,tanah=.82)
        jepang(470,590,'background_japan');jepang(350,396,'background_japan_mobile',sd=15);majapahit(470,590,'background_majapahit');mamluk(470,590,'background_mamluk')
    eropa(620,500,'background_battle',sd=43,tanah=.80);eropa(350,330,'background_battle_mobile',sd=53,tanah=.80);eropa(330,440,'background_small',sd=63,tanah=.86);jepang(330,440,'background_small_japan',sd=73);kemah(1280,440,'background_camp')
    eropa(171,250,'background_mini',sd=83,tanah=.85);jepang(171,250,'background_mini_japan',sd=93)
