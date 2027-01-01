# perisai bundar polos dan pedang perunggu lurus yang meruncing -> perisai.npy, pedang.npy
from toolkit import *; from shield import RP,ZG,zf
K=Kaku(); cangkang(K,'perisai__kulit_perisai',RP,zf,0.,1); cangkang(K,'perisai__kayu_papan',RP,zf,-.0100,-1); gelang_perisai(K,'perisai__kulit_lis',RP-.001,.0078,-.0045); t=np.linspace(0,2*pi,97)[:-1]
for i in range(96): p=np.array([(RP-.020)*np.sin(t[i]),(RP-.020)*np.cos(t[i]),float(zf(RP-.020))+.0006]); q=np.array([(RP-.006)*np.sin(t[i]),(RP-.006)*np.cos(t[i]),float(zf(RP-.006))+.0050]); K.pipa('perisai__kulit_lis',np.array([p,(p+q)/2+[0,0,.0020],q]),.0015,ns=4)
yb=np.linspace(-.30,.30,41); zb=np.where(np.abs(yb)>.12,zf(np.abs(yb))-.0100-.010,ZG); zb=N.gaussian_filter1d(zb,2.2,mode='nearest'); K.pipa('perisai__kayu',np.stack([0*yb,yb,np.minimum(zb,zf(np.abs(yb))-.0190)],1),np.interp(np.abs(yb),[0,.10,.16,.30],[.0125,.0125,.0140,.0110]),ns=10)
for y0 in np.linspace(-.046,.046,19): w=np.linspace(0,2*pi,13)[:-1]; K.pipa('perisai__kulit_lis',np.stack([.0130*np.cos(w),y0+.002*np.cos(w),ZG+.0130*np.sin(w)],1),.0018,True,ns=4)
for y0 in(-.20,.20):
    for d in(-.008,0,.008): w=np.linspace(0,2*pi,17)[:-1]; z0=float(zf(abs(y0)))-.0200; K.pipa('perisai__kulit_lis',np.stack([.0160*np.cos(w),y0+d+0*w,z0+.0145*np.sin(w)],1),.0022,True,ns=5)
o={n:(m if n=='perisai__kulit_perisai' else m[:3]) for n,m in K.hasil().items()}; simpan('perisai.npy',o); jumlah(o)
# pedang 69 cm: bilah segitiga panjang dengan rusuk tengah, gagang berpinggiran dengan isian kayu
K=Kaku(); mata_daun(K,'pedang__perunggu',.060,.545,.0285,.0042,.0036,bentuk=lambda s:1.02-.93*s,nn=30); yg=np.array([-.0850,-.0835,-.072,-.058,-.030,0,.030,.046,.058,.066,.0675]); balok(K,'pedang__perunggu',yg,np.array([.0180,.0235,.0215,.0135,.0125,.0140,.0130,.0190,.0290,.0300,.0285]),np.array([.0040,.0060,.0064,.0062,.0062,.0062,.0062,.0062,.0060,.0056,.0046]),3.)
balok(K,'pedang__kayu',np.array([-.068,-.066,-.030,0,.030,.046,.0475]),np.array([.0110,.0120,.0098,.0112,.0104,.0150,.0140]),np.array([.0078,.0092,.0110,.0118,.0110,.0092,.0078]),2.3)
for y0 in(-.045,.040): paku(K,'pedang__perunggu',np.array([[0,y0,.0104],[0,y0,-.0104]]),np.array([[0,0,1.],[0,0,-1.]]),.0036,.0018)
o={n:m[:3] for n,m in K.hasil().items()}; simpan('pedang.npy',o); jumlah(o)
