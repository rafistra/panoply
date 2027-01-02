# tombak bermata panjang dengan pangkal melebar -> tombak.npy
from toolkit import *
K=Kaku(); YP,YU=-1.115,.640; tombak_lengkap(K,YP,YU,.300,.0112,'jawa',bentuk=((0,.10,.15,.20,.45,.80,1),(.0100,.0110,.0250,.0190,.0200,.0125,.0008)),tebal=.0070); y=np.linspace(.400,.592,14); r=.0112*.93+.0016; K.loft('tombak__lilit_kuning',y,0.,np.interp(y,[.40,.41,.58,.592],[.0112,r+.0006,r+.0010,.0112]),np.interp(y,[.40,.41,.58,.592],[.0112,r+.0006,r+.0010,.0112]),nj=14)
simpan('tombak.npy',{n:x[:3] for n,x in K.hasil().items()}); al=np.concatenate([x[0] for x in K.hasil().values()]); print('tombak cm',round(np.ptp(al[:,1])*100,1)); jumlah(K.hasil())
