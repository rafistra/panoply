# sabuk, pedang bersarung di pinggang kiri, perisai bundar perunggu, dan tombak -> bawaan.npy, perisai.npy, tombak.npy
from toolkit import *
K=Kaku(); ZR=muat('zirah.npy'); BH=muat('bahu.npy'); KN=muat('kain.npy'); CZ=-.015; YS=-.586
D_=awan_titik(*ZR.values(),h=.004); DT=awan_titik(KN['tunik__wol_tunik'],h=.006); DT=DT[(np.abs(DT[:,0])<.24)|(DT[:,1]<-.70)]
# ---- sabuk kulit 6 cm dengan pelat perunggu berderet
c,nn,L=lingkar(D_[np.abs(D_[:,0])<.26],np.array([0,YS,0]),[0,1.,0],.060,off=.0030,ikut=.35); f,fn=sabuk(K,'sabuk__kulit_sabuk',c,nn,.060,.0032); print('sabuk cm',round(L*100))
for dy in(-.026,.026): K.pipa('sabuk__perunggu',c+nn*.0036+[0,dy,0],.0020,True,ns=5)
m=len(c); i0=int(np.argmax(c[:,2]))
for j in range(26): i=(i0+int(round(j*m/26)))%m; p=c[i]+nn[i]*.0032; paku(K,'sabuk__perunggu',p,nn[i],.0062,.0030)
# ---- pedang lurus 72 cm dalam sarung
KH=Kaku(); LS=.560; w_,t_=.0235,.0095; B=lambda nm,y,w,t,pang=2.6,k=KH,nn=18:balok(k,nm,np.asarray(y,float),w,t,pang,nn=nn)
B('pedang__kulit_sarung',[-LS,-LS+.002,-LS+.03,-.004,0],[w_*.74,w_*.82,w_*.92,w_*1.04,w_*1.04],t_); B('pedang__perunggu',[-LS-.016,-LS-.014,-LS+.020,-LS+.060,-LS+.061],[w_*.55,w_*.82,w_*.96,w_*.96+.001,w_*.92],[t_*.8,t_+.001,t_+.0016,t_+.0014,t_])
for y0 in(-.012,-.110,-.210): B('pedang__perunggu',[y0-.0085,y0-.0078,y0+.0078,y0+.0085],w_*1.04+.0012,t_+.0012)
for sg in(1,-1):      # dua gulungan kecil di ujung sarung
    th=np.linspace(0,1,22); w=th*2.6*pi; r=.0125*(1-.72*th); K0=np.stack([sg*(w_*.70+.0125-r*np.cos(w)),-LS+.012+r*np.sin(w),0*w],1); KH.pipa('pedang__perunggu',K0,.0030,ns=6)
B('pedang__perunggu',[.0006,.0012,.0110,.0118],[.0250,.0280,.0270,.0240],[.0098,.0112,.0108,.0096]); B('pedang__gading',[.0118,.0124,.030,.055,.085,.1000],[.0135,.0140,.0125,.0150,.0125,.0145],[.0098,.0102,.0096,.0110,.0096,.0105],2.2); B('pedang__perunggu',[.1000,.1008,.112,.124,.1255],[.0160,.0215,.0230,.0180,.0090],[.0110,.0135,.0140,.0110,.0060],2.2)
kt=cKDTree(np.concatenate([D_,DT,awan_titik(*[m[:3] for m in K.hasil().values()])])); lg=lengan_siaga('ki',np.concatenate([KN['tunik__wol_tunik'][0],BH['bahu__sisik_besi'][0]]))
R,T=sandang(K,KH.hasil(),1,arah_pedang((-8,0,10,20),(36,46,56,66)),[w_,-.050,0],YS-.040,(-.06,-.02,.02,.05),kt,lg,ideal=56,nama='pedang')
for y0 in(-.030,-.090):      # dua tali dari sabuk ke lilitan sarung
    p1=R@np.array([w_*1.04+.0012,y0,0])+T; i=int(np.argmin(np.linalg.norm((c-p1)*[1,0,1],axis=1))); tali_antara(K,'sabuk__kulit_sabuk',c[i]+nn[i]*.0048+[0,-.012,0],p1,kt); gelung(K,'sabuk__kulit_sabuk',c[i]+nn[i]*.0012,nn[i],np.array([0,1.,0]),.0325,.0062)
    w=np.linspace(0,2*pi,21)[:-1]; KL=np.stack([np.sign(np.cos(w))*np.abs(np.cos(w))**.8*(w_*1.04+.0022),y0+0*w,np.sign(np.sin(w))*np.abs(np.sin(w))**.8*(t_+.0022)],1); K.pipa('sabuk__kulit_sabuk',KL@R.T+T,.0026,True,ns=5)
o={n:m[:3] for n,m in K.hasil().items()}; simpan('bawaan.npy',o); jumlah(o)
# ---- perisai bundar perunggu, pusat bidang tepi di titik nol, muka +z
K=Kaku(); RP=.392; HP=.075; zf=lambda r:HP*(1-np.clip(np.asarray(r,float)/RP,0,1)**1.35); cangkang(K,'perisai__perunggu_perisai',RP,zf,0.,1); cangkang(K,'perisai__perunggu_dalam',RP,zf,-.0028,-1,nr=20)
gelang_perisai(K,'perisai__perunggu_tepi',RP-.001,.0062,-.0010)
for r0 in(.330,.265,.200,.135,.070): gelang_perisai(K,'perisai__perunggu_tepi',r0,.0034,float(zf(r0))+.0004,ns=6)      # rusuk melingkar
t=np.linspace(0,2*pi,49)[:-1]; P_=np.stack([.366*np.sin(t),.366*np.cos(t),0*t+float(zf(.366))],1); paku(K,'perisai__perunggu_tepi',P_,u_(P_*[1,1,0]*.7+[0,0,.6]),.0040,.0022)
# satu pegangan besi di tengah, ditahan enam paku
yb=np.linspace(-.105,.105,29); zi=lambda y:zf(np.abs(y))-.0028; zg=.012; K.pipa('perisai__besi',np.stack([0*yb,yb,np.where(np.abs(yb)>.072,zi(yb)-.0125,0)+np.where(np.abs(yb)<=.072,zg+(zi(.072)-.0125-zg)*halus01((np.abs(yb)-.050)/.022),0)],1),.0095,ns=9)
for sg in(1,-1):
    KP=Kaku(); balok(KP,'p',np.array([-.022,-.021,.021,.022]),np.array([.022,.024,.024,.022]),.0016,4.,nn=16); K.tambah('perisai__besi',putar(KP.hasil()['p'],sumbu([1,0,0],-sg*np.degrees(np.arctan((zi(.088)-zi(.132))/.044))),np.array([0,sg*.110,float(zi(.110))-.0026])))
    for x,y in((-.013,sg*.100),(.013,sg*.100),(0,sg*.124)): r_=np.hypot(x,y); paku(K,'perisai__perunggu_tepi',np.array([[x,y,float(zf(r_))]]),[0,0,1.],.0060,.0030); paku(K,'perisai__besi',np.array([[x,y,float(zi(.110))-.0032]]),[0,0,-1.],.0044,.0022)
for y0 in np.linspace(-.044,.044,18): w=np.linspace(0,2*pi,13)[:-1]; K.pipa('perisai__kulit_sabuk',np.stack([.0102*np.cos(w),y0+.002*np.cos(w),zg+.0102*np.sin(w)],1),.0018,True,ns=4)
o={n:m[:3] for n,m in K.hasil().items()}; simpan('perisai.npy',o); jumlah(o)
K=Kaku(); tombak(K,1.98,'kayu','besi',mata=.24,w=.0230,t=.0058,r=.0130,selongsong=.10,kaki='perunggu',ikat='kulit_sabuk'); o={n:m[:3] for n,m in K.hasil().items()}; simpan('tombak.npy',o); jumlah(o); print('tombak m',round(max(m[0][:,1].max() for m in o.values()),3))
