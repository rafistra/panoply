# tekstur buatan sendiri: pelat emas bersulur, sutra berbunga, pita bunga, selempang, rantai berpola wajik, perisai
import numpy as np,cv2,os,sys
D='/home/claude/zirah/page/armours/mughal/'; os.makedirs(D,exist_ok=True); rng=np.random.default_rng(32); TX='/home/claude/zirah/page/textures/'
nz=lambda h,w,sx,sy=None:(lambda x:x/x.std())(cv2.GaussianBlur(rng.standard_normal((h,w)).astype(np.float32),(0,0),sigmaX=sx,sigmaY=sy or sx))
def tulis(f,im,q): open(D+f,'wb').write(cv2.imencode('.jpg',im,[1,q])[1].tobytes())
def simpan(f,im,q=80): tulis(f,np.clip(im[...,::-1],0,255).astype(np.uint8),q-8)      # mutu diturunkan supaya paket di bawah 6,5 MB
def normal(f,h,k,q=82): gx=(np.roll(h,-1,1)-np.roll(h,1,1))*k; gy=(np.roll(h,-1,0)-np.roll(h,1,0))*k; n=np.stack([-gx,gy,np.ones_like(h)],-1); n/=np.linalg.norm(n,axis=-1,keepdims=True); tulis(f,np.clip((n*.5+.5)*255,0,255).astype(np.uint8)[...,::-1],q-6)
class Ukir:      # lapisan tinggi: 1 = emas, 0 = garis gelap, .5 = dasar emas kemerahan
    def __init__(s,W,H,dasar=.5,s_=2): s.k=s_; s.a=np.full((H*s_,W*s_),dasar,np.float32)
    def isi(s,P,v): cv2.fillPoly(s.a,[np.round(np.asarray(P)*s.k*16).astype(np.int32)],float(v),cv2.LINE_AA,4)
    def garis(s,P,w,v,tutup=False): cv2.polylines(s.a,[np.round(np.asarray(P)*s.k*16).astype(np.int32)],tutup,float(v),max(int(round(w*s.k)),1),cv2.LINE_AA,4)
    def titik(s,c,r,v): cv2.circle(s.a,tuple(int(round(q*s.k*16)) for q in c),int(r*s.k*16),float(v),-1,cv2.LINE_AA,4)
    def hasil(s): return cv2.resize(s.a,None,fx=1/s.k,fy=1/s.k,interpolation=cv2.INTER_AREA)
def daun(u,c,a,L,b=.34,lengkung=.5,v=1.,tepi=1.8):      # daun lengkung bergaris tepi gelap
    t=np.linspace(0,1,15); w=np.sin(np.pi*t**.8)*L*b/2; th=a+lengkung*(t-.2); m=np.cumsum(np.stack([np.cos(th),np.sin(th)],1),0)*L/15; n=np.stack([-np.sin(th),np.cos(th)],1); P=np.concatenate([m+n*w[:,None],(m-n*w[:,None])[::-1]])+c; u.isi(P,v); u.garis(P,tepi,0.,True); u.garis((m+c)[2:-2],tepi*.6,.25)
def bunga(u,c,r,k=6,v=1.,a0=0.,tepi=1.8):
    for i in range(k): a=a0+i*2*np.pi/k; q=np.array(c)+r*.58*np.array([np.cos(a),np.sin(a)]); u.titik(q,r*.46+tepi*.6,0.); u.titik(q,r*.46-tepi*.4,v)
    u.titik(c,r*.36+tepi*.5,0.); u.titik(c,r*.30,v)
def sulur(u,c,R,a0,arah,tb=5.,put=1.55,v=1.,nd=9,daunL=.62):      # satu gulungan sulur dari luar ke dalam, berdaun, berbunga di tengah
    t=np.linspace(0,1,90); r=R*(1-.80*t**.9); a=a0+arah*2*np.pi*put*t; P=np.stack([c[0]+r*np.cos(a),c[1]+r*np.sin(a)],1); u.garis(P,tb*1.75,0.); u.garis(P,tb,v)
    for i in np.linspace(3,70,nd).astype(int): s_=1 if (i//7)%2 else -1; th=np.arctan2(*(P[i+1]-P[i])[::-1]); daun(u,P[i],th+arah*s_*.75,R*daunL*(1-.45*t[i]),.42,arah*s_*1.0,v)
    bunga(u,c,R*.27,6,v,a0)
def emas(h,seed=0,gelap=(46,36,26),dasar=(170,118,48),terang=(226,180,88)):      # tinggi -> warna: garis besi gelap, dasar emas kemerahan, hiasan emas kuning
    H,W=h.shape; t=np.clip(h,0,1)[...,None]; G,D_,T=[np.array(c,float) for c in(gelap,dasar,terang)]; im=np.where(t<.5,G+(D_-G)*t*2,D_+(T-D_)*(t*2-1)); aus=np.clip(nz(H,W,46)*.5+nz(H,W,7)*.35-.95,0,1)[...,None]*.55; im=im*(1-aus)+np.array([104,94,80.])*aus; return im*(1+.035*nz(H,W,30)+.022*nz(H,W,1.4))[...,None]
def tepi_pelat(u,W,H,b):      # pinggiran gelap berlubang tempat cincin rantai, lalu dua garis bingkai
    e=b*.30; u.a[:]=u.a; k=u.k; M=int(e*k)
    for sl in(np.s_[:M],np.s_[-M:],np.s_[:,:M],np.s_[:,-M:]): u.a[sl]=.12
    for i in np.linspace(e*.8,W-e*.8,int(W/(e*1.25))): [u.titik((i,y),e*.24,0.02) for y in(e*.52,H-e*.52)]
    for i in np.linspace(e*.8,H-e*.8,int(H/(e*1.25))): [u.titik((x,i),e*.24,0.02) for x in(e*.52,W-e*.52)]
    for q,w in((e,2.2),(e*1.28,1.4),(b*1.18,2.4),(b*1.26,1.4)): u.garis([(q,q),(W-q,q),(W-q,H-q),(q,H-q)],w,0.,True)
def pita(u,p0,p1,lb,n):      # pita bingkai: sulur bergelombang berdaun di antara dua titik
    p0,p1=np.array(p0,float),np.array(p1,float); d=p1-p0; L=np.linalg.norm(d); d/=L; q=np.array([-d[1],d[0]]); t=np.linspace(0,1,n*24+1); P=p0+d*(t*L)[:,None]+q*(np.sin(t*n*2*np.pi)*lb*.24)[:,None]; u.garis(P,5.,0.); u.garis(P,2.8,1.)
    for i in range(2*n):
        j=int((i+.5)*12); s_=1 if i%2 else -1; c=P[min(j,len(P)-2)]; a=np.arctan2(d[1],d[0]); daun(u,c,a+s_*1.0,lb*.50,.46,-s_*1.2,1.,1.4); daun(u,c,a+s_*2.2,lb*.42,.46,s_*1.2,1.,1.4); bunga(u,p0+d*((i+.5)/(2*n)*L)+q*s_*lb*.20,lb*.15,5,1.,0,1.2)
def pelat(f,W,H,b,nx,ny,cermin_=True):
    u=Ukir(W,H); a,z=b*1.32,b*1.32; w_,h_=W-2*a,H-2*z; R=min(w_/nx,h_/ny)*.50
    for j in range(ny):
        for i in range(nx):
            c=(a+w_*(i+.5)/nx,z+h_*(j+.5)/ny); s_=1 if (i+j)%2 else -1; sulur(u,c,R*1.02,np.pi/2*(1 if j%2 else -1),s_*(1 if i<nx/2 else 1),W*.0082)
    for j in range(ny+1):
        for i in range(nx+1): bunga(u,(np.clip(a+w_*i/nx,a+R*.16,W-a-R*.16),np.clip(z+h_*j/ny,z+R*.16,H-z-R*.16)),R*.20,8)
    u.a[:int(b*1.24*u.k)]=.5; u.a[-int(b*1.24*u.k):]=.5; u.a[:,:int(b*1.24*u.k)]=.5; u.a[:,-int(b*1.24*u.k):]=.5; m=b*.73; k=lambda L:max(2,round(L/(b*1.5)))
    pita(u,(b*1.3,m),(W-b*1.3,m),b*.84,k(W-2.6*b)); pita(u,(W-b*1.3,H-m),(b*1.3,H-m),b*.84,k(W-2.6*b)); pita(u,(W-m,b*1.3),(W-m,H-b*1.3),b*.84,k(H-2.6*b)); pita(u,(m,H-b*1.3),(m,b*1.3),b*.84,k(H-2.6*b)); [bunga(u,(x,y),b*.34,8) for x in(m,W-m) for y in(m,H-m)]; tepi_pelat(u,W,H,b)
    h=cv2.GaussianBlur(u.hasil(),(0,0),.6); simpan(f+'.jpg',emas(h),84); normal(f+'_n.jpg',cv2.GaussianBlur(np.minimum(h,.6),(0,0),.8),1.5)
def sutra(S=384):      # gading dengan bunga popi kecil berselang, gaya zaman Shah Jahan
    im=np.broadcast_to(np.array([232,220,190.]),(S,S,3)).copy(); k=4
    def tanam(cx,cy,s,balik):
        L=np.zeros((S*k,S*k,3),np.uint8); A=np.zeros((S*k,S*k),np.uint8); T=lambda x,y:(int((cx+balik*x*s)*k*16),int((cy+y*s)*k*16)); pl=lambda P,c:[cv2.fillPoly(q,[np.array([T(*p) for p in P],np.int32)],v,cv2.LINE_AA,4) for q,v in((L,c),(A,255))]
        HJ,MR,MT,EM=(70,104,58),(178,40,44),(120,18,30),(206,160,70)
        def dn(x,y,a,l,b,c): t=np.linspace(0,1,13); w=np.sin(np.pi*t)*b; m=np.stack([x+np.cos(a)*l*t,y+np.sin(a)*l*t],1); n=np.array([-np.sin(a),np.cos(a)]); pl(np.concatenate([m+n*w[:,None],(m-n*w[:,None])[::-1]]),c)
        for dx in(-.8,.8): pl([(0-.8,34),(.8,34),(1.2+dx,-2),(-1.2+dx,-2)],HJ)
        for a,l in((-2.55,20),(-.6,20),(-2.25,26),(-.9,26)): dn(0,30,a,l,3.2,HJ)
        for a,l in((-2.7,15),(-.45,15)): dn(0,12,a,l,1.6,HJ); q=(np.cos(a)*16,12+np.sin(a)*16); [dn(*q,b_,7,2.6,MR) for b_ in(a-.5,a,a+.5)]
        for a in(-2.75,-2.15,-1.57,-1.0,-.4): dn(0,-3,a,17,5.6,MR)
        for a in(-2.45,-1.85,-1.28,-.7): dn(0,-3,a,11,2.0,MT)
        dn(0,-1,-1.57,7,3.2,EM); a_=cv2.resize(A,(S,S),interpolation=cv2.INTER_AREA)[...,None]/255.; im[:]=im*(1-a_)+cv2.resize(L,(S,S),interpolation=cv2.INTER_AREA)*(a_>0)
    q=S/2; tanam(q*.5,q*.5-8,2.25,1); tanam(q*1.5,q*1.5-8,2.25,-1); y,x=np.mgrid[0:S,0:S]; tn=.5+.5*np.sin((x+y)*2*np.pi*48/S); im*=(.95+.06*tn)[...,None]*(1+.018*nz(S,S,2,1))[...,None]; simpan('silk.jpg',im,86)
def pita_bunga(S=256):      # dasar emas dengan bunga merah dan daun hijau; u berulang tiap satu gambar
    im=np.zeros((S*2,S*2,3),np.uint8); im[:]=(196,150,66); L=S*2; c=lambda x,y:(int(x*L*16),int(y*L*16))
    for y in(.06,.94): cv2.line(im,(0,int(y*L)),(L,int(y*L)),(120,24,32),22,cv2.LINE_AA)
    for a in np.arange(0,2*np.pi,np.pi/3): cv2.ellipse(im,(c(.5+.12*np.cos(a),.5+.12*np.sin(a)),(int(.085*L*16),int(.058*L*16)),0) if False else ((L*(.5+.13*np.cos(a)),L*(.5+.13*np.sin(a))),(.20*L,.13*L),np.degrees(a)),(172,36,42),-1,cv2.LINE_AA)
    cv2.circle(im,c(.5,.5),int(.055*L*16),(238,206,130),-1,cv2.LINE_AA,4)
    for x in(0,1):
        for a in(45,135,225,315): r=np.radians(a); cv2.ellipse(im,((L*(x+.13*np.cos(r)),L*(.5+.15*np.sin(r))),(.24*L,.10*L),a),(66,100,56),-1,cv2.LINE_AA)
        cv2.circle(im,c(x,.5),int(.05*L*16),(172,36,42),-1,cv2.LINE_AA,4)
    im=cv2.resize(im,(S,S),interpolation=cv2.INTER_AREA).astype(float); y,x=np.mgrid[0:S,0:S]; im*=(.88+.14*(.5+.5*np.sin(x*2*np.pi*64/S+np.where(y//3%2,0,np.pi))))[...,None]; simpan('band.jpg',im,84)
def selempang(W=512,H=1536):      # ujung patka: dasar merah, taburan bunga kecil, baris bunga besar di dekat ujung, garis tepi emas
    im=np.zeros((H,W,3),np.uint8); im[:]=(138,26,36); EM=(208,160,72); HJ=(92,122,66); B0=H-460
    for x in(.05,.95): cv2.line(im,(int(x*W),0),(int(x*W),H),EM,12,cv2.LINE_AA)
    for y in(B0,B0+28,H-46): cv2.line(im,(0,y),(W,y),EM,9,cv2.LINE_AA)
    el=lambda c,ax,a,cl:cv2.ellipse(im,((float(c[0]),float(c[1])),(float(ax[0]),float(ax[1])),float(a)),cl,-1,cv2.LINE_AA)
    for i in range(3):
        cx=W*(.215+.285*i); y0=H-72; cv2.line(im,(int(cx),y0),(int(cx),H-318),HJ,7,cv2.LINE_AA)
        for s_ in(1,-1):
            for yy,l in((102,74),(164,66),(226,50)): el((cx+s_*l*.42,H-yy-10),(l,20),-s_*42,HJ)
            el((cx+s_*46,H-272),(34,24),-s_*40,EM)
        for a in(-150,-120,-90,-60,-30): r=np.radians(a); el((cx+32*np.cos(r),H-333+32*np.sin(r)),(62,30),a,(232,186,150) if a%60 else EM)
        el((cx,H-336),(26,26),0,(120,18,30))
    for j in range(8):
        for i in range(2+j%2): cx=W*((.32,.68)[i] if j%2==0 else (.18,.5,.82)[i]); [el((cx+13*np.cos(a),70+130*j+13*np.sin(a)),(20,13),np.degrees(a),EM) for a in np.arange(0,6.2,2*np.pi/5)]
    y,x=np.mgrid[0:H,0:W]; im=im.astype(float)*(.90+.12*(.5+.5*np.sin(x*2*np.pi*128/W+np.where(y//2%2,0,np.pi))))[...,None]*(1+.03*nz(H,W,3))[...,None]; simpan('sash.jpg',im,80)
def kubah(S=640):      # sulur timbul pada kubah helm; u berulang empat kali keliling, v 0 di puncak .. 1 di pita dahi
    u=Ukir(S,S,.5); y=S*.70
    for s_ in(1,-1): sulur(u,(S*(.5+s_*.235),y),S*.185,np.pi/2,s_,6.); sulur(u,(S*(.5+s_*.150),S*.36),S*.120,-np.pi/2,-s_,5.)
    P=np.stack([np.full(40,S*.5),np.linspace(S*.97,S*.16,40)],1); u.garis(P,10.,0.); u.garis(P,5.5,1.); [daun(u,(S*.5,S*q),-np.pi/2+a,S*.11,.40,-a*.9) for q in(.90,.55,.24) for a in(.7,-.7)]; bunga(u,(S*.5,S*.72),S*.058,8); bunga(u,(S*.5,S*.14),S*.050,6)
    for x in(0,S): P=np.stack([np.full(20,float(x)),np.linspace(S*.99,S*.45,20)],1); u.garis(P,10.,0.); u.garis(P,5.5,1.); [daun(u,(x,S*q),-np.pi/2+a,S*.12,.40,-a*.9) for q in(.86,.66) for a in(.7,-.7)]; bunga(u,(x,S*.44),S*.045,6)
    h=cv2.GaussianBlur(u.hasil(),(0,0),.8); t=np.clip(h,0,1)[...,None]; G,D_,T=[np.array(c,float) for c in((48,47,48),(108,108,111),(196,197,200))]; im=np.where(t<.5,G+(D_-G)*t*2,D_+(T-D_)*(t*2-1)); kr=np.clip(nz(S,S,18)*.6+nz(S,S,4)*.4-1.3,0,1)[...,None]*.35; im=im*(1-kr)+np.array([112,78,54.])*kr; simpan('dome.jpg',im*(1+.04*nz(S,S,30)+.02*nz(S,S,1.5))[...,None],84); normal('dome_n.jpg',cv2.GaussianBlur(h,(0,0),1.2),2.4)
def rantai(S=512,n=18):      # cincin besi berselang cincin kuningan membentuk wajik; berulang ke dua arah
    k=2; L=S*k; h=np.zeros((L,L),np.float32); im=np.zeros((L,L,3),np.float32); im[:]=(40,38,37); p=L/n; q=p*.56; ny=int(round(L/q/2))*2; q=L/ny; B1,K1=(150,151,154),(206,158,74)
    for lap in(0,1):
        for j in range(ny):
            if j%2!=lap: continue
            for i in range(-1,n+1):
                x=(i+.5+(j%2)*.5)*p; y=(j+.5)*q; u,v=((x/L)%1),((y/L)%1); d=abs(abs(u-.5)+abs(v-.5)-.5); cl=K1 if d<.068 or (abs(u-.5)+abs(v-.5)<.085) or min(abs(u-.5)+1-abs(v-.5),1)<0 or (min(u,1-u)+min(v,1-v)<.085) else B1
                for yy in(y,y-L,y+L):
                    if -p<yy<L+p: c=(int(x*16),int(yy*16)); r=int(p*.44*16),int(p*.40*16); w=int(p*.17); cv2.ellipse(im,((x,yy),(p*1.12,p*1.0),0),(24,23,22),int(w*1.5),cv2.LINE_AA); cv2.ellipse(h,((x,yy),(p*1.12,p*1.0),0),.25,int(w*1.7),cv2.LINE_AA); cv2.ellipse(im,((x,yy),(p*1.12,p*1.0),0),cl,w,cv2.LINE_AA); cv2.ellipse(h,((x,yy),(p*1.12,p*1.0),0),.7,w,cv2.LINE_AA); cv2.ellipse(h,((x,yy),(p*1.12,p*1.0),0),1.,max(w//2,1),cv2.LINE_AA)
    im=cv2.resize(im,(S,S),interpolation=cv2.INTER_AREA); h=cv2.resize(h,(S,S),interpolation=cv2.INTER_AREA); simpan('mail.jpg',im*(1+.05*nz(S,S,3))[...,None],80); normal('mail_n.jpg',cv2.GaussianBlur(h,(0,0),.7),1.8)
def lengan(W=512,H=1024):      # pelat pelindung lengan: baja dengan bingkai emas dan medali bersulur di tengah serta kedua ujung
    u=Ukir(W,H,.5); b=W*.10; M=np.zeros((H*2,W*2),np.float32)
    def ruang(c,rx,ry): t=np.linspace(0,2*np.pi,90)[:-1]; P=np.stack([c[0]+rx*np.sign(np.cos(t))*np.abs(np.cos(t))**1.5,c[1]+ry*np.sign(np.sin(t))*np.abs(np.sin(t))**1.5],1); cv2.fillPoly(M,[np.round(P*32).astype(np.int32)],1.,cv2.LINE_AA,4); return P
    PP=[ruang((W/2,H*y),W*.34,H*r) for y,r in((.50,.17),(.17,.12),(.83,.12))]
    for (y,r) in((.50,.17),(.17,.12),(.83,.12)): [sulur(u,(W/2+s_*W*.13,H*y),W*.13,np.pi/2,s_,4.) for s_ in(1,-1)]; [bunga(u,(W/2,H*(y+q*r*.55)),W*.055,8) for q in(1,-1)]; bunga(u,(W/2,H*y),W*.05,8)
    k=2; e=int(b*1.25*k); T=np.zeros_like(M); T[:e]=T[-e:]=1; T[:,:e]=T[:,-e:]=1; u.a[T>0]=.5; m=b*.66; pita(u,(b*1.3,m),(W-b*1.3,m),b*.95,4); pita(u,(W-b*1.3,H-m),(b*1.3,H-m),b*.95,4); pita(u,(W-m,b*1.3),(W-m,H-b*1.3),b*.95,9); pita(u,(m,H-b*1.3),(m,b*1.3),b*.95,9); [bunga(u,(x,y),b*.36,8) for x in(m,W-m) for y in(m,H-m)]; [u.garis([(q,q),(W-q,q),(W-q,H-q),(q,H-q)],2.4,0.,True) for q in(b*.10,b*1.22)]; [u.garis(P_,3.,0.,True) for P_ in PP]
    M=cv2.resize(np.maximum(M,T),(W,H),interpolation=cv2.INTER_AREA)[...,None]; h=cv2.GaussianBlur(u.hasil(),(0,0),.6); bj=np.broadcast_to(np.array([150,152,156.]),(H,W,3))*(1+.05*nz(H,W,40)+.035*nz(H,W,1.2,16))[...,None]; simpan('vambrace.jpg',bj*(1-M)+emas(h)*M,84); normal('vambrace_n.jpg',cv2.GaussianBlur(np.minimum(h,.6)*M[...,0]+.12*M[...,0],(0,0),.8),1.4)
def dahi(W=1024,H=128):      # pita emas helm, berulang mendatar
    u=Ukir(W,H); [pita(u,(W*i/4,H/2),(W*(i+1)/4,H/2),H*.86,2) for i in range(4)]; [u.garis([(0,y),(W,y)],3.,0.) for y in(H*.05,H*.11,H*.89,H*.95)]; h=cv2.GaussianBlur(u.hasil(),(0,0),.5); simpan('browband.jpg',emas(h),84); normal('browband_n.jpg',cv2.GaussianBlur(np.minimum(h,.6),(0,0),.8),1.4)
def perisai(S=1024):      # kulit badak dipernis cokelat merah, sulur emas tipis di pinggir
    im=np.broadcast_to(np.array([112,48,24.]),(S,S,3))*(1+.10*nz(S,S,110)+.05*nz(S,S,26)+.025*nz(S,S,3))[...,None]; u=Ukir(S,S,0.); c=S/2
    for r,w in((.462,3.),(.395,2.4),(.300,2.)): t=np.linspace(0,2*np.pi,240); u.garis(np.stack([c+S*r*np.cos(t),c+S*r*np.sin(t)],1),w,1.,True)
    for i in range(24): a=i*2*np.pi/24; s_=1 if i%2 else -1; q=lambda r,b:np.array([c+S*r*np.cos(a+b),c+S*r*np.sin(a+b)]); t=np.linspace(0,1,14); u.garis([q(.428+.022*s_*np.sin(np.pi*x),(x-.5)*2*np.pi/24) for x in t],3.,1.); [daun(u,q(.428,-.03),a+np.pi/2+b_,S*.030,.42,-b_,1.,1.) for b_ in(.8,-.8)]; bunga(u,q(.428-.013*s_,0),S*.0095,5,1.,0,1.)
    for i in range(8): a=i*np.pi/4; q=np.array([c+S*.345*np.cos(a),c+S*.345*np.sin(a)]); bunga(u,q,S*.020,8,1.,a,1.2); [daun(u,q,a+np.pi/2*s_,S*.055,.36,-s_*.8,1.,1.2) for s_ in(1,-1)]
    h=cv2.GaussianBlur(u.hasil(),(0,0),.6)[...,None]*.9; im=im*(1-h)+np.array([204,154,70.])*h; simpan('shield.jpg',im,80)
    im=np.broadcast_to(np.array([126,30,38.]),(256,256,3))*(1+.05*nz(256,256,30)+.05*nz(256,256,1.2))[...,None]; simpan('lining.jpg',im,78)

if __name__=='__main__':
    pilih=sys.argv[1:]; T=dict(depan=lambda:pelat('plate_front',704,976,96,2,3),samping=lambda:pelat('plate_side',624,816,92,2,3),sutra=sutra,pita=pita_bunga,selempang=selempang,kubah=kubah,rantai=rantai,lengan=lengan,dahi=dahi,perisai=perisai)
    for n in pilih or T: T[n]()
    print({f:os.path.getsize(D+f)//1024 for f in os.listdir(D)})
