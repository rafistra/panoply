# helm legiuner tipe Kekaisaran: kubah besi, pelindung dahi, telinga, tengkuk lebar, pipi, palang silang -> kepala.npy
from toolkit import *
K=Kaku(); TB=.0013; CZ=-.004; YE=.050; YT=.146; AX,AZ=.0925,.1130; rj=lambda Q:Q-[0,.02,CZ]; dt=lambda Q:(Q-[0,0,CZ])*[1,0,1]; WR=np.radians
def rim(t):      # tepi bawah kubah: lurus di dahi, naik di atas telinga, turun ke tengkuk
    a=np.abs(np.mod(np.asarray(t,float)+np.pi,2*np.pi)-np.pi); return np.interp(a,WR([0,52,68,78,92,104,116,130,180]),[.046,.044,.034,.030,.030,.020,-.030,-.062,-.070])
def Hh(t,v,o=0.):      # kubah: v 0 di puncak .. 1 di tepi
    t,v=np.broadcast_arrays(np.asarray(t,float),np.asarray(v,float)); r0=rim(t); ph=v*(np.pi/2+.0); L1=(YT-YE)*1.25; L2=np.maximum(YE-r0,0); s=v*(L1+L2+.03); s1=L1+.03; up=np.clip(s/s1,0,1)*np.pi/2; dn=np.clip(s-s1,0,None); y=np.where(s<s1,YE+(YT-YE)*np.cos(up),YE-dn*L2/np.maximum(L2+1e-9,1e-9)); k=np.where(s<s1,np.sin(up)**.92,1.-.10*(np.clip(dn/.12,0,1))**1.5*np.clip(-np.cos(t),0,1)); y=np.where(s<s1,y,np.maximum(y,r0)); p=np.stack([AX*k*np.sin(t),y,CZ+AZ*k*np.cos(t)],-1)
    n=u_(np.stack([p[...,0]/AX**2,np.maximum(p[...,1]-YE,0)/(YT-YE)**2,(p[...,2]-CZ)/AZ**2],-1)+1e-12); return p+n*(np.asarray(o)[...,None] if np.ndim(o) else o)
ts=np.linspace(-np.pi,np.pi,121); vs=np.r_[0,.02,np.linspace(.06,1,30)]; K.lembar('kabuto_kubah__besi',Hh,ts,vs,0.,TB,rj)
a_=np.linspace(-np.pi,np.pi,145)[:-1]; K.pipa('kabuto_kubah__kuningan',Hh(a_,1.,TB*.5),.0016,True,ns=6)      # tepi kuningan
# tengkuk: sirip lebar yang miring ke luar, melindungi leher dan bahu
TN=WR([110,250]); sq=lambda t:np.clip(np.sin((t-TN[0])/(TN[1]-TN[0])*np.pi),0,1)**.42
def Sn(t,w): t,w=np.broadcast_arrays(np.asarray(t,float),np.asarray(w,float)); p=Hh(t,1.); d=np.stack([np.sin(t),0*t,np.cos(t)],-1); L=.066*sq(t)*w; return p+d*L[...,None]-np.stack([0*L,.40*L+1.6*L**2,0*L],-1)+[0,.0012,0]
ts2=TN[0]+(TN[1]-TN[0])*(.5-.5*np.cos(np.linspace(0,np.pi,49))); K.lembar('kabuto_tengkuk__besi',Sn,ts2[1:-1],np.linspace(0,1,9),0.,TB,lambda q:0*q+[0,1,0]); K.pipa('kabuto_tengkuk__kuningan',Sn(ts2[1:-1],1.)+[0,TB*.5,0],.0018,ns=6)
for w in(.30,.62): K.pipa('kabuto_tengkuk__besi',Sn(ts2[6:-6],w)+[0,TB*.6,0],.0019,ns=6)      # rusuk timbul
def rusuk(yk,t0,t1,n=41,o=0.): t=np.linspace(*WR([t0,t1]),n); v=np.array([np.interp(-yk,-Hh(np.full(80,x),np.linspace(0,1,80))[:,1],np.linspace(0,1,80)) for x in t]); return Hh(t,v,TB*.5+o)
for yk in(-.022,-.042): K.pipa('kabuto_kubah__besi',rusuk(yk,132,228),.0024,ns=6)
# pelindung dahi: palang tebal yang menonjol di atas alis
t=np.linspace(*WR([-74,74]),61); f=np.clip((1-np.abs(t)/WR(74))/.16,0,1)**.5; pr=np.array([[.0,.0075],[.0085,.0068],[.0125,.0040],[.0128,.0010],[.0085,-.0022],[.0,-.0035]]); c0=rusuk(.060,-74,74,61); d=u_(np.stack([np.sin(t)/AX,0*t,np.cos(t)/AZ],-1)); S_=np.stack([c0+d*(x*f+.0004)[:,None]+np.array([0,1.,0])*(y*(.35+.65*f))[:,None] for x,y in pr],1); K.tambah('kabuto_dahi__kuningan',mrk(S_,c0[:,None]-d[:,None]*.004,kisi(S_)))
for s_ in(1,-1): P_=c0[[2,-3]][[0 if s_<0 else 1]]; paku(K,'kabuto_dahi__kuningan',P_+dt(P_)*0+u_(dt(P_))*.006,dt(P_),.0055,.0035)
# dua palang besi silang di atas kubah, dipaku
def palang(az):
    v=np.linspace(0,.80,23); A=Hh(np.full(23,az+np.pi),v,TB+.0002)[::-1]; B=Hh(np.full(23,az),v,TB+.0002)[1:]; p=np.concatenate([A,B]); n=u_(rj(p)*[1,1,1]); tg=u_(np.gradient(p,axis=0)); n=u_(n-tg*(n*tg).sum(1,keepdims=True)); K.isi('kabuto_palang__besi',cembung(p,n,.0080,.0036,nj=5,dasar=.0003,ujung=False)); q=p[[1,8,-9,-2]]; paku(K,'kabuto_palang__kuningan',q+n[[1,8,-9,-2]]*.0036,n[[1,8,-9,-2]],.0036,.0022)
palang(0.); palang(np.pi/2); K.bola('kabuto_palang__kuningan',Hh(0.,0.,TB+.0042),.0075,(1,.42,1),2)
# bulan sabit kuningan di antara palang, seperti pada helm dari Hebron
for i in range(4):
    a0=(i+.5)*np.pi/2; ke=di_atas(Hh,a0,.52,TB,rj); q=np.linspace(-1.05,1.05,17); L=np.concatenate([np.stack([.0215*np.sin(q*1.35),-.0215*np.cos(q*1.35)],1),np.stack([.0178*np.sin(q[::-1]*1.25),.0068-.0178*np.cos(q[::-1]*1.25)],1)]); keping(K,'kabuto_palang__kuningan',L*[1,-1],0.,.0011,lambda v,ke=ke:ke(v*[1,1,1]),.0003); c=ke(np.array([[0,.0180,.0010]])); paku(K,'kabuto_palang__kuningan',c,rj(c),.0022,.0014)
# pegangan jinjing di sirip tengkuk
g=np.linspace(0,np.pi,13); c=Sn(np.pi,.60)+[0,TB,0]; K.pipa('kabuto_tengkuk__kuningan',c+np.stack([.021*np.cos(g),.0135*np.sin(g)**.8+.0005,0*g-.003*np.sin(g)],1),.0019,ns=7); [paku(K,'kabuto_tengkuk__kuningan',(c+[s_*.021,.0002,0])[None],[0,1,.2],.0042,.0024) for s_ in(1,-1)]
# pelindung telinga
for s_ in(1,-1):
    t=np.linspace(*WR([80,113]),25); g_=np.clip(np.sin(np.linspace(0,np.pi,25)),0,1)**.6
    def Se(a,w,s_=s_): a,w=np.broadcast_arrays(np.asarray(a,float),np.asarray(w,float)); p=Hh(s_*a,1.); f=np.clip(np.sin((a-WR(80))/WR(33)*np.pi),0,1)**.6; return p+np.stack([s_*.013*f*w,.0015-.004*f*w,0*w],-1)
    K.lembar('kabuto_kubah__kuningan',Se,t[1:-1],np.linspace(0,1,4),0.,.0010,lambda q:0*q+[0,1,0])
# pelindung pipi: mengikuti rahang, dengan dua lekuk untuk mata dan mulut
from scipy.interpolate import PchipInterpolator as PC
m=irisan(-.17,.09,('dT',)); rw=tabel_(m.dT,m.g.lo,m.g.h,CZ,-.165,.08,3.,4.,naik=.002); ys=np.array([-.112,-.108,-.098,-.084,-.070,-.054,-.036,-.016,.004,.030]); FD=PC(ys,WR([66,50,40,33,30,44,44,37,49,50])); FB=PC(ys,WR([78,88,99,104,102,94,86,83,84,88]))
def Sp(a,y): a,y=np.broadcast_arrays(np.asarray(a,float),np.asarray(y,float)); yy=np.clip(y,ys[0],ys[-1]); t=FD(yy)+(FB(yy)-FD(yy))*a; hr=np.linalg.norm((Hh(t,1.)-[0,0,CZ])*[1,0,1],axis=-1)-.0015; r0=rw(t,y)+.0075; w=ss((y+.045)/.065); r=r0*(1-w)+np.maximum(r0,hr)*w+.013*np.clip((a-.80)/.20,0,1)**1.6*ss((-.045-y)/.03); return np.stack([r*np.sin(t),y,CZ+r*np.cos(t)],-1)
for s_ in(1,-1):
    L=list(lembar(Sp,np.r_[0,.03,np.linspace(.1,.9,13),.97,1],np.r_[ys[0],-.1105,np.linspace(-.106,.030,26)],0.,.0012,dt)); us,vs=np.linspace(0,1,9),np.linspace(ys[0],.030,40); e=np.concatenate([Sp(0*vs,vs),Sp(us[1:],us[1:]*0+.030),Sp(0*vs[1:]+1,vs[::-1][1:]),Sp(us[::-1][1:-1],us[1:-1]*0+ys[0])]); n=u_(dt(e)); E=pipa(e+n*.0006,.0015,True,ns=6)
    G=[('kabuto_pipi__besi',L),('kabuto_pipi__kuningan',E)]
    for yy,a in((-.090,.55),(-.020,.52),(-.055,.72)): P_=Sp(a,yy); n_=normal(Sp,np.array(a),np.array(yy)); n_*=np.sign((n_*dt(P_)).sum()); k2=Kaku(); paku(k2,'x',P_+n_*.0012,n_,.0075,.0030); paku(k2,'x',P_+n_*.0032,n_,.0026,.0020); G.append(('kabuto_pipi__kuningan',[m_[:3] for m_ in k2.Z['x']]))
    hg=[]
    for a in(.28,.72): p=Sp(a,.030); t_=u_(Sp(a+.05,.030)-Sp(a-.05,.030)); hg+=pipa(np.array([p-t_*.009+[0,.002,0],p+t_*.009+[0,.002,0]]),.0028,ns=8)
    G.append(('kabuto_pipi__kuningan',hg))
    for nm,M_ in G: K.isi(nm,M_ if s_>0 else cermin(M_))
# lapisan dalam: kain tebal menempel di sisi dalam kubah
K.lembar('kabuto_dalam__lapis',lambda t,v:Hh(t,v*.965),np.linspace(-np.pi,np.pi,61),np.linspace(0,1,18),-.0040,.0036,rj)
# rambut dipotong pendek
m=irisan(-.16,.16,('dT','no')); g=m.g; X,Y,Z=m.X,m.Y,m.Z; th=np.arctan2(X,Z+.012); garis=np.interp(np.abs(th),[0,.55,.95,1.25,1.50,1.75,2.10,3.15],[.066,.062,.044,.004,.022,-.012,-.060,-.072]); rb=g.S(np.minimum(m.dT,.1),.003)-.0042-.0007*np.sin(th*46+4*np.sin(Y*40))-.0005*np.sin(Y*230+th*9); rb=np.where(np.abs(X)<.125,rb,.1); jala(g,'janggut__rambut_kepala',np.maximum(np.maximum(rb,-(rb+.0068)),garis-Y).astype(F4),4600)
for n,v_ in lapis.items(): K.tambah(n,v_[:3])
simpan('kepala.npy',K.hasil()); jumlah(K.hasil())
