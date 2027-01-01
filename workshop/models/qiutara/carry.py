# pedang lurus bergagang cincin dengan dua gelang gantungan di pinggul kiri, tabung panah kulit di pinggul kanan, tombak shuo 4 m (ruang sendiri: ujung bawah di titik nol, y ke atas) -> bawaan.npy, tombak.npy
from toolkit import *
K=Kaku(); rng=np.random.default_rng(12); R0=muat('rok.npy'); YS=-.604; CZ=-.015; pi=np.pi
KH=Kaku(); LS=.760; w_,t_=.0165,.0090
def batang(nm,y,w,t,pang=3.,k=KH,nn=18): balok(k,nm,np.asarray(y,float),w,t,pang,nn=nn)
batang('pedang__lak_cokelat',[-LS,-LS+.002,-.004,0],w_,t_); batang('pedang__perak',[-LS-.0015,-LS-.001,-LS+.044,-LS+.045],w_+.0010,t_+.0010); batang('pedang__perak',[-.030,-.029,.001,.0015],w_+.0012,t_+.0012)
SG=(-.120,-.310)
for y0 in SG: batang('pedang__perak',[y0-.011,y0-.010,y0+.010,y0+.011],w_+.0011,t_+.0011); t=np.linspace(0,2*pi,15)[:-1]; KH.pipa('pedang__perak',np.stack([w_+.0075+.0070*np.cos(t),y0+.0070*np.sin(t),0*t],1),.0014,True,ns=6)
batang('pedang__perak',[.0020,.0030,.0070,.0080],.0185,.0110,2.6); batang('pedang__tali_kulit',[.0085,.010,.155,.1565],.0138,.0094,2.4)
for y0 in np.linspace(.018,.148,14): batang('pedang__perak',[y0-.0016,y0-.0012,y0+.0012,y0+.0016],.0146,.0102,2.4,nn=14)
batang('pedang__perak',[.155,.156,.168,.169],.0148,.0104,2.4); t=np.linspace(0,2*pi,33)[:-1]; KH.pipa('pedang__perak',np.stack([.0250*np.cos(t),.188+.0205*np.sin(t),0*t],1),.0042,True,ns=8)
# tabung panah: kulit hitam membulat, dua belas anak panah dengan bulu di atas
KQ=Kaku(); HT_=.400; y=np.linspace(-HT_,0,12); wt=np.interp(y,[-HT_,-HT_*.6,0],[.0560,.0500,.0440]); tt=np.interp(y,[-HT_,0],[.0300,.0260]); batang('tabung__kulit_hitam',y,wt,tt,2.3,KQ,26)
for y0 in(-HT_+.007,-.200,-.008): a_,b_=np.interp(y0,y,wt)+.0012,np.interp(y0,y,tt)+.0012; batang('tabung__perunggu' if y0>-.1 or y0<-.3 else 'tabung__tepi_merah',[y0-.0085,y0-.0075,y0+.0075,y0+.0085],a_,b_,2.3,KQ,26)
SQ=(-.045,)
for x in(-.030,.030): w=np.linspace(0,2*pi,13)[:-1]; KQ.pipa('tabung__perunggu',np.stack([x+0*w,-.045+.0080*np.cos(w),-.0262-.0045+.0055*np.sin(w)],1),.0016,True,ns=6)
for i in range(12):
    x0,z0=-.030+.012*(i%6),(-.0085 if i<6 else .0085); d=u_(np.array([x0*.55+rng.normal(0,.006),1.,z0*.5+rng.normal(0,.01)])); L=.300+rng.uniform(-.016,.016); p=np.array([x0,-.004,z0]); e=p+d*L; KQ.pipa('tabung__kayu',np.array([p-d*.02,p+d*L*.5,e]),.0036,ns=6); KQ.pipa('tabung__tali_kulit',np.array([e-d*.006,e+d*.003]),.0042,ns=6); a0=rng.uniform(0,2); u1=u_(np.cross(d,[.2,0,1.])); u2=np.cross(d,u1)
    for k in range(3): fi=a0+k*2*pi/3; r_=u1*np.cos(fi)+u2*np.sin(fi); n_=np.cross(d,r_); keping(KQ,'tabung__bulu',np.array([[-.135,.0032],[-.022,.0032],[-.020,.0100],[-.032,.0125],[-.105,.0100]]),-.0004,.0004,lambda Q,e=e,d=d,r_=r_,n_=n_:e+Q[:,:1]*d+Q[:,1:2]*r_+Q[:,2:]*n_,.0001)
X=np.concatenate([titik_permukaan(m[0],m[2],.008) for D in(muat('zirah.npy'),R0) for m in D.values()]); kt=cKDTree(X)
BJ=muat('kain.npy')['jubah__kain_jubah'][0]; sb=R0['sabuk__kulit_hitam'][0]; PG=SINI+'lengan_pegang.npy'; lain=None
if os.path.exists(PG): v=np.load(PG); lain=v[(v[:,0]<-.17)&(v[:,1]<-.25)&(v[:,1]>-.62)]      # ditulis export_model.py: jalankan carry, export_model, lalu carry dan export_model sekali lagi
gantungkan(K,KH.hasil(),'pedang',1,arah_pedang((-5,5,15),(24,32,40,48)),[(w_+.0140,y0,0) for y0 in SG],.052,34,(.04,.08,.12),np.array([w_,SG[0],0]),sb,YS,kt,lengan_siaga('ki',BJ))
gantungkan(K,KQ.hasil(),'tabung',-1,arah_tabung((-28,-18,-8,4,14,22,30,38),(75,90,105,120)),[(x,-.037,-.0305) for x in(-.030,.030)],.060,22,(.06,.02,-.02,-.06,-.10,-.14),np.zeros(3),sb,YS,kt,lengan_siaga('ka',BJ,lain))
o={n:m[:3] for n,m in K.hasil().items()}; simpan('bawaan.npy',o); jumlah(o)
# ================= tombak shuo: gagang 3,65 m berlak merah, mata 35 cm =================
KT=Kaku(); LT=3.620; y=np.r_[.050,np.linspace(.055,LT,34)]; balok(KT,'tombak__lak_merah',y,.0150-.0026*y/LT,.0150-.0026*y/LT,2.,nn=14); balok(KT,'tombak__besi',np.array([0,.012,.045,.085,.090]),np.array([.0015,.0080,.0150,.0166,.0158]),np.array([.0015,.0080,.0150,.0166,.0158]),2.,nn=14)
balok(KT,'tombak__besi',np.array([LT-.095,LT-.093,LT-.01,LT+.045,LT+.070]),np.array([.0134,.0144,.0140,.0108,.0100]),np.array([.0134,.0144,.0140,.0100,.0070]),2.,nn=14)
yb=np.array([0,.012,.045,.100,.200,.270,.300,.312]); wb=np.array([.0098,.0120,.0175,.0190,.0165,.0110,.0045,.0006]); tb=np.array([.0066,.0066,.0062,.0058,.0048,.0034,.0022,.0006]); s=np.linspace(0,yb[-1],28); w1,t1=np.interp(s,yb,wb),np.interp(s,yb,tb); a=np.array([0,.5*pi,pi,1.5*pi]); S=np.stack([np.stack([w1*np.cos(x),LT+.066+s,t1*np.sin(x)],1) for x in a],1)
for i in range(4): g=np.stack([S[:,i],S[:,(i+1)%4]],1); m=kisi(g); c0=g.mean(1)*[0,1,0]; ok=(m[1]*((m[0]-np.repeat(c0,2,0)))).sum()>0; KT.tambah('tombak__baja',m[:3] if ok else (m[0],-m[1],m[2][:,::-1]))
for i in range(64): f=i*2.39996; r0=.0138; L=.125+rng.uniform(-.02,.012); e=np.array([np.cos(f),0,np.sin(f)]); KT.pipa('tombak__rambut_merah',np.array([[0,LT-.055,0]+e*r0,[0,LT-.066,0]+e*(r0+.014),[0,LT-.055-L*.6,0]+e*(r0+.017+rng.uniform(-.003,.004)),[0,LT-.055-L,0]+e*(r0+.011+rng.uniform(-.004,.006))]),.0026,ns=5)
balok(KT,'tombak__perunggu',np.array([LT-.061,LT-.060,LT-.046,LT-.045]),.0162,.0162,2.,nn=16)
o={n:m[:3] for n,m in KT.hasil().items()}; simpan('tombak.npy',o); jumlah(o); print('tombak m',round(max(m[0][:,1].max() for m in o.values()),3))
