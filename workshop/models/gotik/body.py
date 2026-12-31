# badan: dada tiga lapis, pelat pinggul depan, punggung tiga lapis, pelat pinggul belakang, sandaran tombak -> torso.npy, luar_badan.npz
from fluting import *
q=np.load(SINI+'luar_atas.npz'); r=np.load(SINI+'luar_rantai.npz'); lo,h=q['lo'],float(q['h']); aX=np.abs(lo[0]+h*np.arange(q['bdn'].shape[0]))[:,None,None]; bd=np.minimum(q['bdn'],np.where((aX<.215)&(lo[1]+h*np.arange(q['bdn'].shape[1])[None,:,None]<-.57),r['rt'],.2)); ybr=lo[1]+h*np.arange(bd.shape[1])[None,:,None]; bd=np.where((ybr>-.42)&(aX>.160),.2,bd); bd=np.minimum(bd,q['bdn']).astype(F4)
CZ=-.012; K=Kaku(); W=np.radians; luar=lambda Q:(Q-[0,0,CZ])*[1,0,1]
YS_=np.linspace(-.90,-.15,126); AL=np.linspace(0,2*np.pi,145); r_=tabel_(bd,lo,h,CZ,-.90,-.15,3.,3.); R0=r_(AL[None],YS_[:,None])+.0038
yk=[-.90,-.78,-.70,-.64,-.590,-.54,-.48,-.40,-.33,-.26]; ax=PC(yk,[.246,.232,.214,.180,.152,.157,.172,.180,.172,.160])(YS_)[:,None]; azF=PC(yk,[.205,.190,.166,.137,.119,.126,.145,.156,.142,.110])(YS_)[:,None]; azB=PC(yk,[.205,.196,.172,.136,.116,.120,.134,.140,.134,.118])(YS_)[:,None]
s_,c_=np.abs(np.sin(AL))[None],np.cos(AL)[None]; pg=2.3; lon=((s_/ax)**pg+(np.abs(c_)/np.where(c_>0,azF,azB))**pg)**(-1/pg); i=[int(np.argmin(np.abs(YS_-y))) for y in(-.70,-.59,-.50,-.40,-.30)]; print('kain terhadap bentuk dasar mm (depan, sisi, belakang):',[((R0-lon)[j,[0,36,72]]*1000).round(0).tolist() for j in i])
R=np.maximum(R0,lon*(1-ss((YS_+.285)/.05))[:,None]); R=N.gaussian_filter(np.concatenate([R[:,:-1]]*3,1),(2.6,2.6),mode='nearest')[:,144:289]; R=np.maximum(R,R0-.0012); _f=RG((YS_,AL),R,bounds_error=False,fill_value=None)
def rr(t,y): t,y=np.broadcast_arrays(np.asarray(t,float),np.asarray(y,float)); return _f(np.stack([np.clip(y,YS_[0],YS_[-1]),np.mod(t,2*np.pi)],-1)).reshape(t.shape)
def S(t,y,o=0.): t,y=np.broadcast_arrays(np.asarray(t,float),np.asarray(y,float)); r=rr(t,y)+o; return np.stack([r*np.sin(t),y,CZ+r*np.cos(t)],-1)
def F(c,wt,y0,y1): return lambda a,b:(lambda a,b:S(c+wt*a,y0(a)+(y1(a)-y0(a))*(b+1)/2))(*np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)))
kst=lambda v:(lambda a:v+0*a); ab=np.abs; cusp=lambda a,c=.46,t=.0075:t*np.exp(-ab(ab(a)-c)/.035)
lunas=lambda a,k=.0058,w=.045:k*np.exp(-ab(a)/w)
def kipas(wt,y0,y1,yp,f0,f1,n,k,rho,lengkung=0.,tj=.8,bawah=False):      # alur berjari-jari dari titik (0,yp); f0..f1 sudut (derajat) dari garis tengah
    def g(a,b):
        a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); y=y0(a)+(y1(a)-y0(a))*(b+1)/2; x=ab(a)*wt*.150; d=(yp-y) if bawah else (y-yp); ph=np.degrees(np.arctan2(x,d)); rh=np.hypot(x,d); ph2=ph+lengkung*(rh-.10)*100; e=ss((ph-f0)/6)*ss((f1-ph)/9)*ss((rh-rho[0])/(rho[1]-rho[0]))*ss((rho[3]-rh)/(rho[3]-rho[2])); return k*alur(ph2/((f1-f0)/n),tj)*e
    return g
W1,W2=W(89.6),W(90.4)
# ================= dada =================
ya1=lambda a:np.interp(ab(a),[0,.10,.24,.34,.42,.54,.66,.80,.92,1],[-.262,-.252,-.224,-.208,-.206,-.250,-.316,-.374,-.396,-.400]); da0=kst(-.468)
g1=kipas(W1,da0,ya1,-.420,18,104,11,.0030,(.030,.075,.22,.30),.55); G1=pelat(K,'dada',F(0.,W1,da0,ya1),luar,.0,lambda a,b:g1(a,b)*ss((1-b)/.10)+lunas(a),85,37,tepi=.0016)
yt2=lambda a:-.374-.086*ab(a)**.85+cusp(a); G2=pelat(K,'dada',F(0.,W1,kst(-.500),yt2),luar,.0030,lambda a,b:lunas(a),45,9,sisi='a')
yt3=lambda a:-.410-.090*ab(a)**.85+cusp(a); yw=kst(-.594); g3=kipas(W1,yw,yt3,-.632,22,82,9,.0034,(.055,.095,.150,.215),-.35); G3=pelat(K,'dada',F(0.,W1,yw,yt3),luar,.0058,lambda a,b:g3(a,b)*ss((1-b)/.16)+lunas(a)+.0040*ss((-.80-b)/.2),79,33,tepi=.0014)
for G in(G2,G3): [tepi_pelat(K,'dada',G,luar,'atas',a0=x0,a1=x1,r=.0028) for x0,x1 in((-1.,-.055),(.055,1.))]
for G,t in((G3,.056),(G2,.052)): k_=di_atas(lambda a,b,G=G:G(a,b),0.,.985,.0006,luar); bakung(K,'dada',k_,t,.044)
a=np.linspace(-1,1,70); p=G3(a,0*a-.90); n=arah_(G3,luar,a,0*a-.90); K.pipa('dada__baja_gelap',jarak_(p,.012)(p+n*.0002),.0009,ns=4)      # garis tatahan di pinggang
# ================= pelat pinggul depan: empat bilah, yang bawah paling luar =================
yb=[-.592,-.619,-.646,-.673]; WF=W(90)
for i in range(4):
    y1=lambda a,i=i:yb[i]+.004-.006*ab(a)+cusp(a,.42,.0060)*(i>0)+.004*np.exp(-ab(a)/.06); of=.0016+.0013*i
    if i<3: y0=lambda a,i=i:yb[i]-.036-.004*ab(a)+0*a; G=pelat(K,'dada',F(0.,WF,y0,y1),luar,of,lambda a,b:lunas(a,.0045,.05),45,5,sisi='a')
    else:
        yo=lambda a:np.interp(ab(a),[0,.06,.12,.17,.24,.40,.70,1],[-.716,-.717,-.727,-.744,-.750,-.735,-.718,-.708]); G=pelat(K,'dada',F(0.,WF,yo,y1),luar,of,lambda a,b:lunas(a,.0045,.05)*ss((b+1)/.3)+.0022*alur(ab(a)*9+.2*b)*ss((ab(a)-.62)/.12)*ss((.97-ab(a))/.05)*ss((1-ab(b))/.3),73,11,tepi=.0014)
        [tepi_pelat(K,'dada',G,luar,'bawah',a0=x0,a1=x1,r=.0030,jambul=.0058) for x0,x1 in((-1.,-.25),(.25,1.))]
    if i: k_=di_atas(lambda a,b,G=G:G(a,b),0.,.97,.0006,luar); bakung(K,'dada',k_,.022,.030)
    paku_garis(K,'dada',G,luar,np.array([-.95,.95]),np.array([.2,.2]))
# ================= punggung =================
yp1=lambda a:np.interp(ab(a),[0,.08,.20,.32,.42,.54,.66,.80,.92,1],[-.232,-.220,-.198,-.188,-.196,-.240,-.300,-.360,-.392,-.400]); pi_=np.pi
gp=lambda wt,y0,y1:kipas(wt,y0,y1,-.640,-9,58,9.5,.0036,(.075,.13,.40,.50),0.,.8)
def dgn(y0,y1,wt=W2): g=gp(wt,y0,y1); return lambda a,b:g(a,b)*ss((1-b)/.08)
B1=pelat(K,'punggung',F(pi_,W2,kst(-.47),yp1),luar,-.0006,dgn(kst(-.47),yp1),69,31,tepi=.0016)
yq2=lambda a:-.318-.128*ab(a)**.8+cusp(a,.5); B2=pelat(K,'punggung',F(pi_,W2,kst(-.500),yq2),luar,.0018,dgn(kst(-.500),yq2),63,15,sisi='a')
yq3=lambda a:-.372-.118*ab(a)**.8+cusp(a,.5); B3=pelat(K,'punggung',F(pi_,W2,yw,yq3),luar,.0040,(lambda g:lambda a,b:g(a,b)+.0040*ss((-.82-b)/.18))(dgn(yw,yq3)),67,25,tepi=.0014)
for G in(B2,B3): [tepi_pelat(K,'punggung',G,luar,'atas',a0=x0,a1=x1,r=.0026) for x0,x1 in((-1.,-.44),(.44,1.))]
tepi_pelat(K,'punggung',B1,luar,'atas',a0=-.34,a1=.34,r=.0028); k_=di_atas(lambda a,b:B1(a,b),0.,.985,.0010,luar); bakung(K,'punggung',lambda q:k_(np.asarray(q)*[1,-1,1]),.034,.030,jns='emas',lubang=False)
yc=[-.594,-.624,-.654]
for i in range(3):
    y1=lambda a,i=i:yc[i]+.004-.004*ab(a)+cusp(a,.40,.006)*(i>0); y0=(lambda a,i=i:yc[i]-.040+0*a) if i<2 else (lambda a:-.704-.098*np.clip(1-ab(a),0,1)**1.7-.012*np.clip(1-ab(a)/.10,0,1)); g=kipas(W2,y0,y1,-.470,-9,62,9.5,.0034,(.13,.16,.40,.50),0.,.8,True)
    G=pelat(K,'punggung',F(pi_,W2,y0,y1),luar,.0004+.0012*i,lambda a,b,g=g:g(a,b)*ss((1+b)/.06),63,5 if i<2 else 19,tepi=.0013,sisi='a' if i<2 else None); paku_garis(K,'punggung',G,luar,np.array([-.95,.95]),np.array([.2,.2]))
# ================= tali samping, sandaran tombak =================
for s in(1,-1):
    for y in(-.470,-.545):
        t=np.linspace(W(76),W(104),13)*s; p=S(t,y+0*t); n=u_(luar(p)); p=p+n*.0092; K.isi('dada__kulit',[Sj.pita(p,np.repeat([[0,1.,0]],13,0),.0024,.0080)]); q4=bulatkan(.018,.022,.004,4); i=6; wd=u_(np.cross([0,1.,0],n[i])); K.pipa('dada__emas',p[i]+n[i]*.0026+q4[:,:1]*wd+q4[:,1:2]*[0,1.,0],.0016,True,ns=6); K.pipa('dada__emas',np.array([p[i]+n[i]*.0032+[0,v,0] for v in(-.011,.011)]),.0012,ns=5); paku(K,'dada__emas',p[[1,-2]]+n[[1,-2]]*.0012,n[[1,-2]],.0032,.0022)
tS,yS=-W(38),-.336; k_=di_atas(lambda a,b:S(a,b),tS,yS,.0046,luar); pl=np.array([(-.020,-.034),(.006,-.040),(.024,-.018),(.026,.012),(.012,.036),(-.014,.036),(-.024,.010)]); keping(K,'dada__emas',pl,0,.0024,k_,.0008); e=np.concatenate([pl,pl[:1]]); e3=k_(np.c_[jarak_(e,.006)(e),0*jarak_(e,.006)(e)[:,0]+.0024]); tepi_emas(K,'dada',e3,u_(luar(e3)),e3-e3.mean(0),r=.0018,jambul=.0050)
p=k_(np.array([[-.004,-.026,.004],[-.004,-.026,.016],[-.010,-.024,.034],[-.020,-.018,.052],[-.034,-.006,.062],[-.040,.008,.064]])); p=Cs(np.arange(6),p)(np.linspace(0,5,23)); wd=k_(np.array([[0,.0,.02],[0,.01,.02]])); K.isi('dada__emas_tua',[Sj.pita(p,np.repeat(u_(wd[1]-wd[0])[None],23,0),.0050,np.linspace(.013,.008,23)[:,None])]); paku(K,'dada__emas',k_(np.array([[.008,.018,.0024],[-.010,.020,.0024],[.010,-.012,.0024]])),luar(k_(np.array([[0,0,.0]])))[0],.0040,.0030)
o=K.hasil(); simpan('torso.npy',{n:m[:3] for n,m in o.items()}); jumlah(o); np.savez(SINI+'luar_badan.npz',R=R+.006,YS=YS_,AL=AL,CZ=CZ)
