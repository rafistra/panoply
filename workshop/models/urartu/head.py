# helm perunggu runcing 31 cm dengan empat garis timbul di tepi dan lambang garis timbul di depan; topi wol di dalam -> kepala.npy
from toolkit import *
K=Kaku(); M=Mangkuk(np.array([0,.10,.22,.34,.46,.58,.70,.80,.90,.97,1.]),np.array([0,.026,.056,.090,.126,.160,.196,.228,.264,.294,.308]),np.array([1.,1.010,.995,.945,.850,.715,.540,.385,.220,.100,.028]),YR=.022,ZC=.002,AX=.1040,AF=.1230,AB=.1225); print('kepala ke helm mm',M.jarak_kepala())
a=np.linspace(0,2*pi,97); K.lembar('kabuto_mangkuk__perunggu_helm',M,a,np.linspace(0,1,40),0.,.0014,M.luar); K.bola('kabuto_mangkuk__perunggu_helm',[0,M.YR+M.H+.001,M.ZC],.0044,(1,1.4,1),1)
K.lembar('kabuto_dalam__wol_topi',M,np.linspace(0,2*pi,49),np.linspace(-.0,.90,14),-.0046,.0036,M.luar); aa=a[:-1]; K.pipa('kabuto_dalam__wol_topi',M(aa,0*aa+.006,-.0034),.0042,True,ns=6)
for s0 in(.014,.046,.078,.110): K.pipa('kabuto_garis__perunggu',M(aa,0*aa+s0,.0016),.0021,True,ns=6)
# lambang: garis tengah panjang, dua garis samping melengkung keluar, dan garis dasar
def g(t,s,r=.0026): K.pipa('kabuto_lambang__perunggu',M(np.asarray(t,float),np.asarray(s,float),.0016),r,ns=7)
g(np.zeros(40),np.linspace(.150,.985,40),np.linspace(.0034,.0018,40)); g(np.linspace(-.66,.66,40),np.full(40,.150),.0030)
u=np.linspace(0,1,26)
for sg in(1,-1): g(sg*(.30+.34*u**2.2),.150+.270*u); K.bola('kabuto_lambang__perunggu',M(np.array(sg*.64),np.array(.420),.0016),.0040,1.,1); K.bola('kabuto_lambang__perunggu',M(np.array(sg*.66),np.array(.150),.0016),.0038,1.,1)
o={n:m[:3] for n,m in K.hasil().items()}; simpan('kepala.npy',o); jumlah(o)
