# sabuk lebar, pedang pendek bersarung lengkung, kapak berduri, perisai angka delapan, tombak -> bawaan.npy, perisai.npy, tombak.npy
from toolkit import *; from shield import tepi,zf
K=Kaku(); ZR=muat('zirah.npy'); BH=muat('bahu.npy'); KN=muat('kain.npy'); YS=-.575
D_=awan_titik(*ZR.values(),h=.004); DT=awan_titik(KN['tunik__wol_tunik'],h=.006); DT=DT[(np.abs(DT[:,0])<.24)|(DT[:,1]<-.80)]
c,nn,L=lingkar(D_[np.abs(D_[:,0])<.27],np.array([0,YS,0]),[0,1.,0],.066,off=.0030,ikut=.35); f,fn=sabuk(K,'sabuk__kulit_sabuk',c,nn,.066,.0034); print('sabuk cm',round(L*100)); m=len(c); i0=int(np.argmax(c[:,2]))
for dy in(-.029,-.021,.021,.029): K.pipa('sabuk__perunggu',c+nn*.0038+[0,dy,0],.0019,True,ns=5)
z_=np.arange(0,m,3); zz=np.array([c[i%m]+nn[i%m]*.0042+[0,.013*(1 if j%2 else -1),0] for j,i in enumerate(z_)]); K.pipa('sabuk__perunggu',zz,.0015,True,ns=5)
for j,sg in enumerate((-1,1)): K.pipa('sabuk__kulit_tepi',np.array([c[i0]+nn[i0]*.0062+[sg*.013,.024*q,0] if k%2 else c[i0]+nn[i0]*.0062+[-sg*.013,.024*q,0] for k,q in enumerate(np.linspace(-1,1,6))]),.0019,ns=5)
def ikat(nm,R,T,y0s,w_,t_,kt):
    for y0 in y0s:
        w=np.linspace(0,2*pi,21)[:-1]; KL=np.stack([np.cos(w)*(w_+.0022),y0+0*w,np.sin(w)*(t_+.0022)],1)@R.T+T; K.pipa(nm,KL,.0026,True,ns=5); p1=KL.mean(0); i=int(np.argmin(np.linalg.norm((c-p1)*[1,0,1],axis=1))); j=int(np.argmin(np.linalg.norm(KL-c[i],axis=1))); tali_antara(K,nm,c[i]+nn[i]*.0052+[0,-.018,0],KL[j],kt); gelung(K,nm,c[i]+nn[i]*.0012,nn[i],np.array([0,1.,0]),.0355,.0062)
# ---- pedang pendek 50 cm: sarung melengkung di ujung, pangkal gagang berbentuk bulan sabit
KH=Kaku(); w_,t_=.0230,.0085; v=np.linspace(0,1,40); y=-.385*v; x=-.060*np.clip((v-.55)/.45,0,1)**2; wi=w_*np.interp(v,[0,.7,.93,1.],[1.02,.94,.66,.34]); ti=t_*np.interp(v,[0,.8,1.],[1.,.95,.62]); T=u_(np.gradient(np.stack([x,y],1),axis=0)); Nn=np.stack([-T[:,1],T[:,0]],1); th=np.linspace(0,2*pi,21); S=np.stack([np.stack([x+Nn[:,0]*wi*np.cos(q),y+Nn[:,1]*wi*np.cos(q),ti*np.sin(q)],1) for q in th],1); mm=kisi(S); ct=np.repeat(S[:,:-1].mean(1),21,0); ok=(mm[1]*(mm[0]-ct)).sum()>0; KH.tambah('pedang__kulit_sarung',mm[:3] if ok else (mm[0],-mm[1],mm[2][:,::-1]))
e=S[-1,:-1].mean(0); KH.bola('pedang__perunggu',e+[-.002,-.001,0],.0098,(1,1,.75),2); B=lambda nm,y,w,t,pang=2.4,nn=18:balok(KH,nm,np.asarray(y,float),w,t,pang,nn=nn)
for y0 in(-.012,-.095): B('pedang__perunggu',[y0-.0075,y0-.0068,y0+.0068,y0+.0075],w_*1.02+.0012,t_+.0012)
B('pedang__perunggu',[.0006,.0014,.012,.0128],[.0255,.0270,.0240,.0200],[.0088,.0098,.0090,.0078]); B('pedang__kayu_gelap',[.0120,.014,.045,.078,.092],[.0130,.0135,.0112,.0130,.0135],[.0100,.0104,.0092,.0100,.0100],2.2)
q=np.linspace(-1,1,29); K0=np.stack([.036*np.sin(q*1.35),.128-.036*np.cos(q*1.35),0*q],1); KH.pipa('pedang__gading',K0,.0092*np.clip((1.06-np.abs(q))/.5,.30,1),ns=10); KH.bola('pedang__gading',[0,.092,0],.0118,(1.1,.8,.95),2)
lengan_=np.concatenate([KN['tunik__wol_tunik'][0],BH['bahu__sisik'][0]]); kt=cKDTree(np.concatenate([D_,DT,awan_titik(*[m_[:3] for m_ in K.hasil().values()])]))
R_,T_=sandang(K,KH.hasil(),1,arah_pedang((-8,0,10,20),(36,46,56,66)),[w_,-.050,0],YS-.056,(-.06,-.02,.02,.05),kt,lengan_siaga('ki',lengan_),ideal=42,nama='pedang'); ikat('pedang__kulit_tepi',R_,T_,(-.030,),w_*1.02,t_,kt)
# ---- kapak perunggu bermata melebar dengan empat duri di punggungnya, diselipkan di kanan
KP=Kaku(); KP.pipa('kapak__kayu',np.array([[0,y_,0] for y_ in np.linspace(-.40,.075,9)]),np.interp(np.linspace(-.40,.075,9),[-.40,-.34,.03,.075],[.0125,.0108,.0108,.0100]),ns=10); KP.bola('kapak__kayu',[0,-.402,0],.0135,(1,.7,1),2)
u=np.linspace(0,1,22); mid=np.stack([.010+.088*u,.018-.020*u**1.6],1); hw=.017+.034*u**2.1; tb=np.interp(u,[0,.15,1.],[.0125,.0085,.0010]); pr=[(-1,0.),(-.9,.7),(0,1.),(.9,.7),(1,0.),(.9,-.7),(0,-1.),(-.9,-.7),(-1,0.)]; S=np.stack([np.stack([mid[:,0]+.010*u*(1-a_*a_),mid[:,1]+hw*a_,tb*b_],1) for a_,b_ in pr],1); mm=kisi(S); ct=np.repeat(S[:,:-1].mean(1),9,0); ok=(mm[1]*(mm[0]-ct)).sum()>0; KP.tambah('kapak__perunggu',mm[:3] if ok else (mm[0],-mm[1],mm[2][:,::-1]))
balok(KP,'kapak__perunggu',np.array([-.004,-.003,.039,.040]),np.array([.0160,.0172,.0172,.0160]),np.array([.0150,.0162,.0162,.0150]),2.1,nn=20)
for y_ in(.003,.0125,.0225,.032): KP.pipa('kapak__perunggu',np.array([[-.012,y_,0],[-.028,y_+.001,0],[-.042,y_+.003,0]]),np.array([.0052,.0042,.0018]),ns=8)
for y_ in np.arange(-.345,-.255,.0058): w=np.linspace(0,2*pi,13)[:-1]; KP.pipa('kapak__kulit_tepi',np.stack([.0122*np.cos(w),y_+.001*np.cos(w),.0122*np.sin(w)],1),.0026,True,ns=5)
p0=np.array([0,-.398,0]); KP.pipa('kapak__wol_lis',np.array([p0,p0+[.016,-.020,0],p0+[.010,-.055,0]]),.0022,ns=6); [KP.pipa('kapak__wol_lis',np.array([p0+[.010,-.053,0],p0+[.010+.010*np.cos(q),-.075,.010*np.sin(q)],p0+[.010+.013*np.cos(q),-.105,.013*np.sin(q)]]),.0018,ns=5) for q in np.linspace(0,2*pi,9)[:-1]]
kt=cKDTree(np.concatenate([D_,DT,awan_titik(*[m_[:3] for m_ in K.hasil().values()])]))
R_,T_=sandang(K,KP.hasil(),-1,[((mi,ha),sumbu([0,1.,0],-ha)@sumbu([1,0,0],mi)@sumbu([0,1.,0],q)) for mi in(0,8,16,24) for ha in(-8,0) for q in(70,90,110)],[0,-.050,0],YS+.005,(-.07,-.04,-.01,.03),kt,lengan_siaga('ka',lengan_),ideal=10,nama='kapak'); ikat('kapak__kulit_tepi',R_,T_,(-.055,),.0110,.0110,kt)
o={n:m_[:3] for n,m_ in K.hasil().items()}; simpan('bawaan.npy',o); jumlah(o)
# ---- perisai
K=Kaku(); PP=Papan(tepi(),zf,.012); PP.muka(K,'perisai__kulit_sapi',0.,1); PP.muka(K,'perisai__kulit_dalam',-.010,-1); g=PP.garis(1.,-.005,170); K.pipa('perisai__kulit_tepi',g,.0078,True,ns=9)
gi=PP.garis(.955,.0010,110)
for i in range(0,110): p,q=gi[i],gi[(i+1)%110]; d=p+(q-p)*.55; K.pipa('perisai__kulit_tali',np.array([p,(p+d)/2+[0,0,.0016],d]),.0013,ns=4)
zb=lambda x,y:float(zf(x,y))-.0115
for y_ in(.300,-.300): x=np.linspace(-.245,.245,15); K.pipa('perisai__kayu',np.stack([x,0*x+y_,zf(x,0*x+y_)-.0200],1),.0095,ns=8)
y_=np.linspace(-.400,.400,41); zk=zf(0*y_,y_)-.0330; zg=-.012; h_=halus01((np.abs(y_)-.060)/.050); K.pipa('perisai__kayu',np.stack([0*y_,y_,zg+(zk-zg)*h_],1),.0110,ns=10)
for yy in np.arange(-.046,.0461,.0054): w=np.linspace(0,2*pi,13)[:-1]; K.pipa('perisai__kulit_tali',np.stack([.0128*np.cos(w),yy+.001*np.cos(w),zg+.0128*np.sin(w)],1),.0026,True,ns=5)
for yy in(.300,-.300):
    for s1 in(1,-1): q=np.linspace(-1,1,7); K.pipa('perisai__kulit_tali',np.stack([.016*q,yy+.016*q*s1,zk[np.argmin(np.abs(y_-yy))]-.0118+0*q-.0*q],1),.0024,ns=5)
o={n:m_ if 'sapi' in n else m_[:3] for n,m_ in K.hasil().items()}; simpan('perisai.npy',o); jumlah(o)
K=Kaku(); tombak(K,2.00,'kayu','perunggu',mata=.21,w=.0215,t=.0056,r=.0130,selongsong=.11,kaki='perunggu',ikat='kulit_tepi'); o={n:m_[:3] for n,m_ in K.hasil().items()}; simpan('tombak.npy',o); jumlah(o)
