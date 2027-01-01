# kapak perunggu sempit dan busur berujung melengkung -> kapak.npy, busur.npy
from toolkit import *; from bow import BENTUK,TALI
G=Kaku(); kapak_soket(G,'kapak','perunggu','kayu','kulit_lis',bawah=-.560,atas=.060,panjang=.112,turun=.022,lebar=(.0130,.0100),pasak=(-.50,-.36)); o={n:(m[0]+[0,.430,0],*m[1:3]) for n,m in G.hasil().items()}; simpan('kapak.npy',o); jumlah(o)
K=Kaku(); busur(K,'busur__kayu_busur',BENTUK,r=(.0130,.0085),pipih=.72,tali=None,genggam='busur__kulit_lis',n=81)
K.pipa('busur__tali_busur',np.array([[0,-.455,TALI-.0075],[0,0,TALI-.0075],[0,.455,TALI-.0075]]),.0016,ns=5)
for s in(-1,1):
    K.pipa('busur__tali_busur',np.array([[0,s*.455,TALI-.0075],[0,s*.470,-.1420],[0,s*.482,-.1240]]),.0016,ns=5)
    for d in(0,.0045,.009): w=np.linspace(0,2*pi,13)[:-1]; i=s*(.474+d*.55); K.pipa('busur__tali_busur',np.stack([.0078*np.cos(w),0*w+i-s*.0020*np.sin(w),-.1315+d*2.0+.0068*np.sin(w)],1),.0014,True,ns=5)
o={n:m[:3] for n,m in K.hasil().items()}; simpan('busur.npy',o); jumlah(o); print(np.concatenate([m[0] for m in o.values()]).min(0).round(3),np.concatenate([m[0] for m in o.values()]).max(0).round(3))
