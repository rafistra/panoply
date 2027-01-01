# belati tembaga di pita pinggang, perisai kulit sapi, dan tombak setinggi orang -> bawaan.npy, perisai.npy, tombak.npy
from toolkit import *; from shield import *
K=Kaku(); KN=muat('kain.npy'); KM=MANEKIN['manekin']; RK=awan_titik(*KN.values(),h=.004); BD=titik_permukaan(KM[0],KM[2],.006); BD=BD[(np.abs(BD[:,0])<.20)&(BD[:,1]<-.35)&(BD[:,1]>-1.05)]
# ---- belati dalam sarung kulit, terselip miring di kiri depan pita
KH=Kaku(); w_,t_=.0175,.0060; B=lambda nm,y,w,t,pang=2.4:balok(KH,nm,np.asarray(y,float),w,t,pang,nn=16)
B('belati__kulit_sarung',[-.205,-.203,-.170,-.010,0],[.004,.0060,.0110,w_,w_],t_); B('belati__kulit_tali',[-.022,-.0214,-.0066,-.006],w_+.0014,t_+.0014)
B('belati__tembaga',[.0004,.0010,.0100,.0106],[.0140,.0160,.0150,.0120],[.0050,.0060,.0060,.0050]); B('belati__kayu',[.0106,.0112,.040,.070,.0900],[.0105,.0112,.0098,.0108,.0120],[.0070,.0076,.0070,.0076,.0080]); B('belati__gading',[.0900,.0908,.100,.112,.1140],[.0120,.0190,.0215,.0150,.0060],[.0080,.0110,.0120,.0095,.0050],2.)
kt=cKDTree(np.concatenate([RK,BD])); lg=lengan_siaga('ki',np.zeros((1,3))+[.5,-1,0]) if 0 else None
R,T=sandang(K,KH.hasil(),1,arah_pedang((-4,4,12),(20,30,40)),[0,-.030,0],-.606,(.02,.05,.08),kt,lg,xs=(.06,.30),ideal=30,nama='belati',jarak=.0030)
for y0 in(-.016,): p=R@np.array([0,y0,0])+T; w=np.linspace(0,2*pi,25)[:-1]; K.pipa('belati__kulit_tali',np.stack([(w_+.0032)*sq_(np.cos(w),.8),y0+0*w,(t_+.0032)*sq_(np.sin(w),.8)],1)@R.T+T,.0024,True,ns=5)
o={n:m[:3] for n,m in K.hasil().items()}; simpan('bawaan.npy',o); jumlah(o)
# ---- perisai: kulit sapi pada rangka kayu, tepinya dijahit, palang genggam kayu tegak di belakang
K=Kaku(); PP=Papan(tepi(),zf,.007); PP.muka(K,'perisai__kulit_sapi',0.,1); PP.muka(K,'perisai__kulit_dalam',-.0070,-1); c=PP.garis(1.,-.0035,170); K.pipa('perisai__kulit_tepi',c,.0078,True,ns=8)
q=PP.garis(.955,.0006,120); q2=PP.garis(1.,.0010,120)
for i in range(120): K.pipa('perisai__kulit_tali',np.array([q[i],(q[i]+q2[i])/2+[0,0,.0040],q2[i]+[0,0,.0046]]),.0013,ns=4)
R_=PP.garis(.90,-.0155,120); K.pipa('perisai__kayu',R_,.0090,True,ns=8)
for y0 in(-.285,.235): x=np.linspace(-lebar(np.array(y0))*.90,lebar(np.array(y0))*.90,21); K.pipa('perisai__kayu',np.stack([x,0*x+y0,zf(x,y0)-.0170],1),.0095,ns=8)
yb=np.linspace(-.300,.250,35); z=np.where((yb>-.270)&(yb<.222),0,1); zb=np.interp(yb,[-.300,-.270,-.16,-.10,.10,.16,.222,.250],[-.030,-.032,-.040,ZG,ZG,-.040,-.032,-.030])+zf(0*yb,yb)*0+.018*0; zb=N.gaussian_filter1d(zb,1.5,mode='nearest'); K.pipa('perisai__kayu',np.stack([0*yb,yb,np.minimum(zb,zf(0*yb,yb)-.0360)],1),np.interp(np.abs(yb),[0,.10,.16,.30],[.0125,.0125,.0140,.0110]),ns=10)
for y0 in(-.285,.235):
    for s in(-1,1): w=np.linspace(0,2*pi,17)[:-1]; zc=(float(zf(0,y0))-.0170+min(ZG,-.03))/2; K.pipa('perisai__kulit_tali',np.stack([s*.006+.0150*np.cos(w),y0+s*.0135*np.cos(w),float(zf(0,y0))-.0285+.0238*np.sin(w)],1),.0026,True,ns=5)
o={n:(m if n in('perisai__kulit_sapi',) else m[:3]) for n,m in K.hasil().items()}; simpan('perisai.npy',o); jumlah(o)
# ---- tombak 170 cm: daun tembaga dengan rusuk tengah, tangkainya masuk ke kayu dan diikat tali kulit
K=Kaku(); L=1.70; r=.0120; mt=.225; LT=L-mt-.010; y=np.r_[0,.003,np.linspace(.01,LT,30)]; rr=r-.0016*y/LT; rr[0]=r*.6; balok(K,'tombak__kayu',y,rr,rr,2.,nn=14); balok(K,'tombak__tembaga',np.array([LT-.004,LT,LT+.018]),np.array([.0070,.0070,.0085]),np.array([.0040,.0040,.0042]),2.2,nn=12); mata_daun(K,'tombak__tembaga',LT+.006,mt,.0235,.0050,.0038)
for k in range(13): w_=np.linspace(0,2*pi,15)[:-1]; K.pipa('tombak__kulit_tali',np.stack([(rr[-1]+.0014)*np.cos(w_),LT-.006-.0042*k+.0008*np.sin(w_),(rr[-1]+.0014)*np.sin(w_)],1),.0021,True,ns=5)
o={n:m[:3] for n,m in K.hasil().items()}; simpan('tombak.npy',o); jumlah(o); print('tombak m',round(max(m[0][:,1].max() for m in o.values()),3))
