# pedang besi panjang di kiri, perisai perunggu berbentuk topi bertepi, dan tombak -> bawaan.npy, perisai.npy, tombak.npy
from toolkit import *
K=Kaku(); ZR=muat('zirah.npy'); BH=muat('bahu.npy'); KN=muat('kain.npy')
D_=awan_titik(*ZR.values(),h=.004); DT=awan_titik(KN['tunik__wol_tunik'],h=.006); DT=DT[(np.abs(DT[:,0])<.24)|(DT[:,1]<-.70)]; AL=np.concatenate([D_,DT])
# ---- tali pedang: dua lilitan tipis di pinggul, di bawah sabuk perunggu
c,nn,L=lingkar(D_[np.abs(D_[:,0])<.28],np.array([.0,-.655,0]),u_(np.array([.10,1.,0])),.022,off=.0030,ikut=.3); sabuk(K,'pedang__kulit_sabuk',c,nn,.022,.0030)
KH=Kaku(); LS=.700; w_,t_=.0230,.0092; B=lambda nm,y,w,t,pang=2.6,k=KH,nn=18:balok(k,nm,np.asarray(y,float),w,t,pang,nn=nn)
B('pedang__kulit_sarung',[-LS,-LS+.002,-LS+.03,-.004,0],[w_*.66,w_*.74,w_*.86,w_*1.04,w_*1.04],t_); B('pedang__perunggu',[-LS-.014,-LS-.012,-LS+.030,-LS+.070,-LS+.071],[w_*.46,w_*.70,w_*.89,w_*.92,w_*.88],[t_*.8,t_+.001,t_+.0016,t_+.0014,t_]); B('pedang__perunggu',[-.030,-.0292,-.0008,0],w_*1.04+.0012,t_+.0012)
B('pedang__besi',[.0006,.0012,.0090,.0098],[.0290,.0320,.0300,.0270],[.0098,.0112,.0108,.0096]); B('pedang__kayu_gagang',[.0098,.0104,.030,.055,.085,.1040],[.0135,.0140,.0120,.0140,.0120,.0150],[.0098,.0102,.0096,.0108,.0096,.0110],2.2); B('pedang__besi',[.1040,.1048,.112,.124,.1255],[.0200,.0270,.0290,.0200,.0090],[.0110,.0130,.0130,.0110,.0060],2.2)
for y0 in(.030,.055,.080): B('pedang__perunggu',[y0-.0020,y0-.0016,y0+.0016,y0+.0020],.0150,.0116,2.2)
kt=cKDTree(np.concatenate([AL,awan_titik(*[m[:3] for m in K.hasil().values()])])); lg=lengan_siaga('ki',np.concatenate([KN['tunik__wol_tunik'][0],BH['bahu__sisik'][0]]))
R,T=sandang(K,KH.hasil(),1,arah_pedang((0,10,20),(30,40,50,60)),[w_,-.060,0],-.690,(-.06,-.02,.02,.05),kt,lg,ideal=44,nama='pedang')
for y0 in(-.040,-.120):
    p1=R@np.array([w_*1.04+.0012,y0,0])+T; i=int(np.argmin(np.linalg.norm((c-p1)*[1,0,1],axis=1))); tali_antara(K,'pedang__kulit_sabuk',c[i]+nn[i]*.0044,p1,kt); gelung(K,'pedang__kulit_sabuk',c[i]+nn[i]*.0012,nn[i],np.array([0,1.,0]),.0135,.0062)
    w=np.linspace(0,2*pi,21)[:-1]; KL=np.stack([np.sign(np.cos(w))*np.abs(np.cos(w))**.8*(w_*1.04+.0022),y0+0*w,np.sign(np.sin(w))*np.abs(np.sin(w))**.8*(t_+.0022)],1); K.pipa('pedang__kulit_sabuk',KL@R.T+T,.0026,True,ns=5)
o={n:m[:3] for n,m in K.hasil().items()}; simpan('bawaan.npy',o); jumlah(o)
# ---- perisai: tepi datar 7 cm, dinding rendah 3,5 cm, lalu kerucut; garis tengah 72 cm, tinggi 19 cm
from shield import RP,zf,XG,XS,ZG
K=Kaku(); cangkang(K,'perisai__perunggu_perisai',RP,zf,0.,1,nr=64); cangkang(K,'perisai__perunggu_dalam',RP,zf,-.0026,-1,nr=64)
gelang_perisai(K,'perisai__perunggu_tepi',RP-.001,.0050,-.0035); balok(K,'perisai__perunggu_tepi',np.array([-.016,-.0155,-.001,0]),RP+np.array([-.0012,0,0,-.0012]),RP+np.array([-.0012,0,0,-.0012]),2.,nn=96,R=np.array([[1,0,0],[0,0,-1],[0,1,0.]])) if 0 else None
for r0 in(.352,.301,.283,.200,.110): gelang_perisai(K,'perisai__perunggu_tepi',r0,.0020,float(zf(r0))+.0006,ns=6)
# pegangan: satu besar untuk tangan, dua kecil dengan tali untuk siku; kepala pakunya berkubah di muka
def gagang(x,y0,L,zg,r,paku_):
    yb=np.linspace(-L/2,L/2,27); zi=float(zf(abs(x)))-.0030; z=np.where(np.abs(yb)>L*.36,zi-.004+(r-.004),zg+(zi-.004-zg)*halus01((np.abs(yb)-L*.24)/(L*.12))); z=np.minimum(z,zf(np.hypot(x,y0+yb))-.0036-r*.9); K.pipa('perisai__perunggu_gagang',np.stack([0*yb+x,y0+yb,z],1),r,ns=9)
    for y in paku_: p=np.array([x,y0+y,float(zf(np.hypot(x,y0+y)))]); d=1e-3; e=float(zf(np.hypot(x,y0+y)+d)-zf(np.hypot(x,y0+y)))/d; n=u_(np.array([-e*x,-e*(y0+y),np.hypot(x,y0+y)])); paku(K,'perisai__perunggu_tepi',p[None]+n*0,n,.0075,.0050)
gagang(XG,0.,.190,ZG,.0090,(-.088,.088)); [gagang(XS,sg*.120,.060,float(zf(.16))-.030,.0050,(-.026,.026)) for sg in(1,-1)]
for y0 in np.linspace(-.040,.040,17): w=np.linspace(0,2*pi,13)[:-1]; K.pipa('perisai__kulit_sabuk',np.stack([XG+.0098*np.cos(w),y0+.002*np.cos(w),ZG+.0098*np.sin(w)],1),.0018,True,ns=4)
o={n:m[:3] for n,m in K.hasil().items()}; simpan('perisai.npy',o); jumlah(o)
K=Kaku(); tombak(K,2.05,'kayu','besi',mata=.28,w=.0210,t=.0060,r=.0130,selongsong=.10,kaki=None,ikat='kulit_sabuk'); o={n:m[:3] for n,m in K.hasil().items()}; simpan('tombak.npy',o); jumlah(o); print('tombak m',round(max(m[0][:,1].max() for m in o.values()),3))
