# pedang bergagang bulatan di pinggul kiri, perisai kecil, dan tombak -> bawaan.npy, perisai.npy, tombak.npy
from toolkit import *; from shield import RP,ZG,zf
K=Kaku(); ZI=muat('zirah.npy'); RB=muat('rumbai.npy'); KN=muat('kain.npy'); BH=muat('bahu.npy')
D_=awan_titik(*[m[:3] for m in ZI.values()],*[m[:3] for m in RB.values()],h=.004); DT=awan_titik(KN['tunik__wol_tunik'],h=.006); DT=DT[(np.abs(DT[:,0])<.24)|(DT[:,1]<-.70)]; AL=np.concatenate([D_,DT]); MT=awan_titik(muat('mantel.npy')['mantel__wol_mantel'][:3],h=.006); MT=MT[MT[:,1]<-.35]
c,nn,L=lingkar(D_[np.abs(D_[:,0])<.28],np.array([.0,-.590,0]),u_(np.array([.24,1.,0])),.022,off=.0030,ikut=.3); sabuk(K,'pedang__kulit_sabuk',c,nn,.022,.0030); paku(K,'pedang__perunggu',c[::9]+nn[::9]*.0030,nn[::9],.0050,.0026)
KH=Kaku(); LS=.625; w_,t_=.0340,.0100; B=lambda nm,y,w,t,pang=3.,k=KH,nn=20:balok(k,nm,np.asarray(y,float),w,t,pang,nn=nn)
B('pedang__kulit_sarung',[-LS,-LS+.002,-LS+.05,-.10,-.004,0],[w_*.56,w_*.62,w_*.68,w_*.96,w_,w_],t_); B('pedang__perunggu',[-LS-.012,-LS-.010,-LS+.028,-LS+.050,-LS+.051],[w_*.40,w_*.60,w_*.69,w_*.71,w_*.66],[t_*.8,t_+.001,t_+.0016,t_+.0014,t_])
for sx in(-1,1): y=np.linspace(-LS+.01,-.002,24); W_=np.interp(y,[-LS,-LS+.05,-.10,0],[w_*.62,w_*.68,w_*.96,w_]); KH.pipa('pedang__perunggu',np.stack([sx*(W_-.0015),y,0*y],1),.0034,ns=7)
for y0 in(-.030,-.185): ww=np.interp(y0,[-.10,0],[w_*.93,w_]); B('pedang__perunggu',[y0-.0095,y0-.0085,y0+.0085,y0+.0095],ww+.0024,t_+.0020)
for y0 in(-.030,-.185):
    for sx in(-1,1): gelung(KH,'pedang__perunggu',np.array([sx*(np.interp(y0,[-.10,0],[w_*.93,w_])+.0080),y0,0]),np.array([1.,0,0]),np.array([0,1.,0]),.0070,.0075,r=.0018)
B('pedang__perunggu',[.0006,.0012,.0100,.0110],[.0330,.0360,.0340,.0310],[.0110,.0124,.0120,.0108]); B('pedang__gading',[.0110,.0116,.035,.060,.088,.0930],[.0135,.0145,.0122,.0146,.0122,.0140],[.0104,.0108,.0102,.0114,.0102,.0108],2.2)
for y0 in(.022,.048,.076): B('pedang__perunggu',[y0-.0022,y0-.0018,y0+.0018,y0+.0022],.0156,.0124,2.2)
for x,y,r in((-.0190,.1030,.0118),(0,.1060,.0130),(.0190,.1030,.0118),(-.0105,.1210,.0105),(.0105,.1210,.0105)): KH.bola('pedang__perunggu',np.array([x,y,0]),r,(1,1,.95),1)
KH.bola('pedang__batu',np.array([0,.1060,.0095]),.0062,(1,1,.8),0); KH.bola('pedang__batu',np.array([0,.1060,-.0095]),.0062,(1,1,.8),0); KH.bola('pedang__perunggu',np.array([0,.1345,0]),.0062,(1,1.1,1),0)
kt=cKDTree(np.concatenate([AL,MT,awan_titik(*[m[:3] for m in K.hasil().values()])])); lg=lengan_siaga('ki',np.concatenate([KN['tunik__wol_tunik'][0],BH['bahu__kulit_lidah'][0]]))
R,T=sandang(K,KH.hasil(),1,arah_pedang((0,10,20,30),(58,64,70,76,82)),[w_,-.060,0],-.680,(.02,.05,.08,.10),kt,lg,ideal=64,nama='pedang')
for y0 in(-.030,-.185):
    sx=1 if (R@np.array([1.,0,0]))[1]>0 else -1; p1=R@np.array([sx*(w_+.0090),y0,0])+T; i=int(np.argmin(np.linalg.norm((c-p1)*[1,.4,1],axis=1))); tali_antara(K,'pedang__kulit_sabuk',c[i]+nn[i]*.0044,p1,kt); gelung(K,'pedang__perunggu',c[i]+nn[i]*.0012,nn[i],np.array([0,1.,0]),.0135,.0062)
o={n:m[:3] for n,m in K.hasil().items()}; simpan('bawaan.npy',o); jumlah(o)
# ---- perisai
K=Kaku(); cangkang(K,'perisai__kulit_perisai',RP,zf,0.,1,n=73,nr=34); cangkang(K,'perisai__kayu_papan',RP,lambda r:.010*(1-(np.clip(r,0,RP)/RP)**2),-.0080,-1,n=65,nr=14); gelang_perisai(K,'perisai__perunggu',RP-.001,.0062,-.0030); gelang_perisai(K,'perisai__perunggu',.0375,.0028,float(zf(.0375))+.0008,ns=7,n=48); w=np.linspace(0,2*pi,25)[:-1]; paku(K,'perisai__perunggu',np.stack([.170*np.sin(w),.170*np.cos(w),0*w+float(zf(.170))],1),np.tile([0,0,1.],(24,1)),.0055,.0030)
r_=np.linspace(0,.036,10); w=np.linspace(0,2*pi,41); G=np.stack([np.stack([r*np.sin(w),r*np.cos(w),0*w+float(zf(r))+.0010],1) for r in r_]); m=kisi(G); K.tambah('perisai__perunggu',m[:3] if m[1][:,2].sum()>0 else (m[0],-m[1],m[2][:,::-1]))
yb=np.linspace(-.120,.120,33); zb=np.where(np.abs(yb)>.085,.010*(1-(yb/RP)**2)-.0080-.008,ZG); K.pipa('perisai__kulit_lis',np.stack([0*yb,yb,N.gaussian_filter1d(zb,1.8,mode='nearest')],1),.0100,ns=10)
for y0 in(-.110,.110): paku(K,'perisai__perunggu',np.array([[0,y0,-.0165]]),np.array([[0,0,-1.]]),.0062,.0030)
o={n:(m if n=='perisai__kulit_perisai' else m[:3]) for n,m in K.hasil().items()}; simpan('perisai.npy',o); jumlah(o)
K=Kaku(); tombak(K,2.12,'kayu','besi',mata=.215,w=.0245,t=.0058,r=.0125,selongsong=.095,kaki='perunggu',ikat='kulit_lis'); o={n:m[:3] for n,m in K.hasil().items()}; simpan('tombak.npy',o); jumlah(o)
