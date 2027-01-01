# pedang panjang bersarung di pinggul kiri dan tombak berat -> bawaan.npy, tombak.npy
from toolkit import *
K=Kaku(); ZI=muat('zirah.npy'); KN=muat('kain.npy'); LG=muat('lengan.npy'); KK=muat('kaki.npy')
RT=awan_titik(KN['rantai__rantai'][:3],h=.005); RT=RT[(np.abs(RT[:,0])<.25)&(RT[:,1]<-.35)]; D_=np.concatenate([awan_titik(*[m[:3] for m in ZI.values()],h=.004),RT]); AL=np.concatenate([D_,awan_titik(KK['kaki__besi_ruas'],h=.006)])
c,nn,L=lingkar(D_,np.array([.0,-.655,0]),u_(np.array([.20,1.,0])),.030,off=.0030,ikut=.3); sabuk(K,'pedang__kulit_sabuk',c,nn,.030,.0032); paku(K,'pedang__perunggu',c[::8]+nn[::8]*.0032,nn[::8],.0062,.0030)
KH=Kaku(); LS=.760; w_,t_=.0270,.0095; B=lambda nm,y,w,t,pang=2.8,k=KH,nn=18:balok(k,nm,np.asarray(y,float),w,t,pang,nn=nn)
B('pedang__kulit_sarung',[-LS,-LS+.002,-LS+.05,-.10,-.004,0],[w_*.62,w_*.70,w_*.80,w_*.97,w_,w_],t_); B('pedang__perunggu',[-LS-.012,-LS-.010,-LS+.030,-LS+.060,-LS+.061],[w_*.44,w_*.66,w_*.80,w_*.84,w_*.78],[t_*.8,t_+.001,t_+.0016,t_+.0014,t_]); B('pedang__perunggu',[-.034,-.0332,-.0008,0],w_+.0016,t_+.0014)
B('pedang__perunggu',[.0006,.0012,.0120,.0130],[.0400,.0440,.0420,.0380],[.0095,.0110,.0106,.0092]); B('pedang__kayu_gagang',[.0130,.0136,.040,.075,.110,.1160],[.0135,.0145,.0125,.0140,.0125,.0140],[.0098,.0104,.0098,.0106,.0098,.0104],2.2); B('pedang__perunggu',[.1160,.1168,.126,.140,.1415],[.0190,.0250,.0270,.0190,.0090],[.0115,.0135,.0135,.0115,.0060],2.2)
for sx in(-1,1): KH.bola('pedang__perunggu',np.array([sx*.0435,.0065,0]),.0070,(1,1,1),0)
# geseran sarung di muka luar: tempat sabuk lewat
B2=Kaku(); balok(B2,'pedang__perunggu',np.array([-.205,-.204,-.096,-.095]),.0075,.0030,3.,nn=10); [KH.tambah(n,(m[0]+[0,0,t_+.010],*m[1:])) for n,m in B2.hasil().items()]
for y0 in(-.196,-.104): KH.bola('pedang__perunggu',np.array([0,y0,t_+.004]),.0085,(1,1,.8),0)
kt=cKDTree(np.concatenate([AL,awan_titik(*[m[:3] for m in K.hasil().values()])])); lg=lengan_siaga('ki',np.concatenate([KN['tunik__wol_tunik'][0],LG['lengan__besi_ruas'][0]]))
R,T=sandang(K,KH.hasil(),1,arah_pedang((0,10,20,30),(46,54,62,70)),[w_,-.060,0],-.700,(-.04,0,.04,.08),kt,lg,ideal=58,nama='pedang')
for y0 in(-.196,-.104):
    p1=R@np.array([0,y0,t_+.010])+T; i=int(np.argmin(np.linalg.norm((c-p1)*[1,.3,1],axis=1))); tali_antara(K,'pedang__kulit_sabuk',c[i]+nn[i]*.0046,p1,kt,r=.0036); gelung(K,'pedang__perunggu',c[i]+nn[i]*.0012,nn[i],np.array([0,1.,0]),.0170,.0066)
o={n:m[:3] for n,m in K.hasil().items()}; simpan('bawaan.npy',o); jumlah(o)
K=Kaku(); tombak(K,3.30,'kayu','besi',mata=.290,w=.0230,t=.0075,r=.0155,selongsong=.130,kaki='besi',ikat='kulit_lis',rusuk=.0052); o={n:m[:3] for n,m in K.hasil().items()}; simpan('tombak.npy',o); jumlah(o)
