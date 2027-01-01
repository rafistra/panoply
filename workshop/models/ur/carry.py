# kapak tembaga terselip di ikat pinggang dan tombak bermata sempit -> bawaan.npy, tombak.npy
from toolkit import *
K=Kaku(); KN=muat('kain.npy'); KM=MANEKIN['manekin']; RK=awan_titik(*[m for n,m in KN.items() if n.startswith('rok')],h=.004); BD=titik_permukaan(KM[0],KM[2],.006); BD=BD[(np.abs(BD[:,0])<.20)&(BD[:,1]<-.35)&(BD[:,1]>-1.15)]
KP=Kaku(); kapak_soket(KP,"kapak","tembaga","kayu","kulit_lis")
kt=cKDTree(np.concatenate([RK,BD])); R_,T_=sandang(K,KP.hasil(),-1,[((mi,ha),sumbu([0,1.,0],-ha)@sumbu([1,0,0],mi)@sumbu([0,1.,0],q)) for mi in(-16,-8,0,8) for ha in(-8,0,8) for q in(70,90,110)],[0,-.060,0],-.606,(.02,.05,.08),kt,None,xs=(.125,.32),ideal=0,nama='kapak',jarak=.0030)
w=np.linspace(0,2*pi,25)[:-1]; p0=R_@np.array([0,-.060,0])+T_; d=KN['rok__wol_pita'][0]; near=d[np.argmin(np.linalg.norm(d-p0,axis=1))]; n_=u_((p0-near)*[1,0,1]); tg=np.cross([0,1.,0],n_); rr=float(np.linalg.norm((p0-near)*[1,0,1]))
for dy in(-.008,.008): K.pipa('kapak__kulit_lis',p0-n_*(rr-.0105)/2+np.outer(np.cos(w),n_)*((rr+.0105)/2+.003)+np.outer(np.sin(w),tg)*.0150+[0,dy,0],.0028,True,ns=6)
o={n:m[:3] for n,m in K.hasil().items()}; simpan('bawaan.npy',o); jumlah(o)
# tombak 165 cm: mata panjang dan sempit berpenampang belah ketupat, tangkainya masuk ke kayu dan diikat
K=Kaku(); L=1.65; r=.0122; mt=.300; LT=L-mt-.030; y=np.r_[0,.003,np.linspace(.01,LT,30)]; rr=r-.0016*y/LT; rr[0]=r*.6; balok(K,'tombak__kayu',y,rr,rr,2.,nn=14); balok(K,'tombak__tembaga',np.array([LT-.004,LT,LT+.030,LT+.036]),np.array([.0062,.0062,.0058,.0070]),np.array([.0056,.0056,.0052,.0058]),2.2,nn=12); mata_daun(K,'tombak__tembaga',LT+.030,mt,.0150,.0062,.0034)
for k in range(15): w_=np.linspace(0,2*pi,15)[:-1]; K.pipa('tombak__kulit_lis',np.stack([(rr[-1]+.0014)*np.cos(w_),LT-.006-.0042*k+.0008*np.sin(w_),(rr[-1]+.0014)*np.sin(w_)],1),.0021,True,ns=5)
o={n:m[:3] for n,m in K.hasil().items()}; simpan('tombak.npy',o); jumlah(o)
