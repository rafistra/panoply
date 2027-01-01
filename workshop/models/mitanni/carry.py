# sabuk, pedang pendek bersarung di kiri, tabung panah di kanan, busur komposit, dan anak panah -> bawaan.npy, busur.npy, panah.npy
from toolkit import *; from bow import BENTUK
K=Kaku(); ZR=muat('zirah.npy'); BH=muat('bahu.npy'); KN=muat('kain.npy'); YS=-.575
D_=awan_titik(*[m for n,m in ZR.items()],h=.004); DT=awan_titik(KN['tunik__wol_tunik'],h=.006); DT=DT[(np.abs(DT[:,0])<.26)|(DT[:,1]<-.80)]
c,nn,L=lingkar(D_[np.abs(D_[:,0])<.27],np.array([0,YS,0]),[0,1.,0],.046,off=.0030,ikut=.35); f,fn=sabuk(K,'sabuk__kulit_sabuk',c,nn,.046,.0034); print('sabuk cm',round(L*100)); m=len(c); i0=int(np.argmax(c[:,2]))
for dy in(-.019,.019): K.pipa('sabuk__kulit_merah',c+nn*.0036+[0,dy,0],.0019,True,ns=5)
gelung(K,'sabuk__perunggu',c[i0]+nn[i0]*.0050,np.array([1.,0,0]),np.array([0,1.,0]),.0175,.0265,r=.0032); K.pipa('sabuk__perunggu',np.array([c[i0]+nn[i0]*.0075+[-.016,0,0],c[i0]+nn[i0]*.0085,c[i0]+nn[i0]*.0075+[.012,0,0]]),.0026,ns=6)
def ikat(K,nm,c,nn,R,T,y0s,w_,t_,kt):
    for y0 in y0s:
        p1=R@np.array([0,y0,0])+T; i=int(np.argmin(np.linalg.norm((c-p1)*[1,0,1],axis=1))); w=np.linspace(0,2*pi,21)[:-1]; KL=np.stack([np.cos(w)*(w_(y0)+.0022),y0+0*w,np.sin(w)*(t_(y0)+.0022)],1)@R.T+T; K.pipa(nm,KL,.0026,True,ns=5); j=int(np.argmin(np.linalg.norm(KL-c[i],axis=1))); tali_antara(K,nm,c[i]+nn[i]*.0052+[0,-.010,0],KL[j],kt); gelung(K,nm,c[i]+nn[i]*.0012,nn[i],np.array([0,1.,0]),.0250,.0062)
# ---- pedang pendek 50 cm: bilah daun perunggu dalam sarung kulit, gagang berpinggiran dengan isian kayu dan tulang
KH=Kaku(); LS=.375; w_,t_=.0250,.0085; B=lambda nm,y,w,t,pang=2.4,nn=18:balok(KH,nm,np.asarray(y,float),w,t,pang,nn=nn)
B('pedang__kulit_sarung',[-LS,-LS+.003,-LS+.03,-LS+.12,-.10,-.004,0],[.006,.0105,.0165,.0235,w_*.94,w_*1.02,w_*1.02],[.005,.0065,t_*.9,t_,t_,t_,t_]); B('pedang__perunggu',[-LS-.010,-LS-.008,-LS+.020,-LS+.045,-LS+.046],[.0050,.0100,.0158,.0188,.0180],[.0050,.0072,t_*.95+.001,t_*.97+.001,t_*.9])
for y0 in(-.014,-.085): B('pedang__perunggu',[y0-.0085,y0-.0078,y0+.0078,y0+.0085],w_*1.02+.0012,t_+.0012)
yg=np.array([.0006,.004,.014,.030,.060,.082,.096,.104,.1055]); B('pedang__perunggu',yg,np.array([.0245,.0262,.0205,.0128,.0138,.0150,.0215,.0235,.0200]),np.array([.0058,.0066,.0066,.0062,.0062,.0062,.0064,.0060,.0040]),3.2); B('pedang__kayu',yg[2:8]+[.002,0,0,0,0,-.002],np.array([.0165,.0098,.0108,.0120,.0180,.0195]),np.array([.0078,.0100,.0108,.0100,.0084,.0070]),2.4); B('pedang__tulang',[.050,.0505,.0575,.058],[.0112,.0120,.0120,.0112],[.0108,.0116,.0116,.0108],2.4)
kt=cKDTree(np.concatenate([D_,DT,awan_titik(*[m_[:3] for m_ in K.hasil().values()])])); lengan_=np.concatenate([KN['tunik__wol_tunik'][0],BH['bahu__sisik_kecil'][0]])
R_,T_=sandang(K,KH.hasil(),1,arah_pedang((-8,0,10,20),(36,46,56,66)),[w_,-.050,0],YS-.046,(-.06,-.02,.02,.05),kt,lengan_siaga('ki',lengan_),ideal=40,nama='pedang'); ikat(K,'pedang__kulit_merah',c,nn,R_,T_,(-.030,),lambda y:w_*1.02,lambda y:t_,kt)
# ---- tabung panah 64 cm di pinggul kanan
KQ=Kaku(); r0,r1=.050,.030; tabung_panah(KQ,'tabung','kulit_tabung','kulit_merah',.62,r0,r1,y_pita=(.06,.30,.54,.78,.95),panah=dict(n=12,batang='tabung__kayu_panah',bulu='tabung__bulu',tinggi=.165),dalam='kulit_gelap')
kt=cKDTree(np.concatenate([D_,DT,awan_titik(*[m_[:3] for m_ in K.hasil().values()])])); R_,T_=sandang(K,KQ.hasil(),-1,[((mi,ha),sumbu([0,1.,0],-ha)@sumbu([1,0,0],mi)) for mi in(16,22,28,34) for ha in(-8,0,8)],[0,-.14,0],YS-.020,(-.12,-.09,-.06,-.03),kt,lengan_siaga('ka',lengan_),ideal=24,nama='tabung'); ikat(K,'tabung__kulit_merah',c,nn,R_,T_,(-.06,-.20),lambda y:r0+(r1-r0)*(-y/.62)+.0014,lambda y:(r0+(r1-r0)*(-y/.62))*.78+.0014,kt)
o={n:m_[:3] for n,m_ in K.hasil().items()}; simpan('bawaan.npy',o); jumlah(o)
# ---- busur komposit bersudut
K=Kaku(); c=busur(K,'busur__kulit_kayu',BENTUK,r=(.0125,.0078),pipih=.92,tali='busur__tali_busur',genggam='busur__kulit_merah',n=81); d=np.linalg.norm(np.diff(c,axis=0),axis=1).sum(); print('panjang busur cm',round(d*100,1))
for y0 in(.18,.31,.43):
    for sg in(1,-1): i=int(np.argmin(np.abs(c[:,0]-sg*y0))); t_=u_(c[i+1]-c[i-1]); w=np.linspace(0,2*pi,15)[:-1]; r=.0125-.0047*(abs(y0)/.545)**1.4+.0006; [K.pipa('busur__perunggu',np.stack([r*np.cos(w),c[i,0]+e*t_[0]-t_[1]*r*.92*np.sin(w),c[i,1]+e*t_[1]+t_[0]*r*.92*np.sin(w)],1),.0018,True,ns=5) for e in(-.004,0,.004)]
for i in(1,-2): w=np.linspace(0,2*pi,13)[:-1]; [K.pipa('busur__tali_busur',np.stack([.0078*np.cos(w),c[i,0]+e+0*w,c[i,1]+.0074*np.sin(w)],1),.0015,True,ns=4) for e in(-.003,0,.003)]
o={n:m_[:3] for n,m_ in K.hasil().items()}; simpan('busur.npy',o); jumlah(o)
# ---- anak panah 82 cm bermata perunggu, dipegang di tengah; +y ke arah mata
K=Kaku(); K.pipa('panah__kayu_panah',np.array([[0,y,0] for y in np.linspace(-.40,.36,9)]),.0042,ns=8); mata_daun(K,'panah__perunggu',.355,.062,.0105,.0030); q=np.zeros(3); anak_panah(K,'panah__kayu_panah',np.array([0,-.30,0]),np.array([0,-1.,0]),.105,r=.0042,bulu='panah__bulu',panjang_bulu=.085,lebar=.011)
K.pipa('panah__kulit_merah',np.array([[0,.335,0],[0,.350,0],[0,.366,0]]),.0050,ns=8)
o={n:m_[:3] for n,m_ in K.hasil().items()}; simpan('panah.npy',o); jumlah(o)
