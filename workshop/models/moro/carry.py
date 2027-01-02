# tombak dan taming (perisai bundar berukir) -> tombak.npy, perisai.npy
from toolkit import *
K=Kaku(); tombak_lengkap(K,-1.115,.500,.405,.0120,'moro',lilit=((.300,12),(.405,8)),bentuk=((0,.05,.16,.32,.75,1),(.0070,.0072,.0135,.0190,.0125,.0006)),tebal=.0070); simpan('tombak.npy',{n:x[:3] for n,x in K.hasil().items()}); al=np.concatenate([x[0] for x in K.hasil().values()]); print('tombak cm',round(np.ptp(al[:,1])*100,1))
KS=Kaku(); zf=lambda r:.030*ss(1-(np.asarray(r)-.022)/.045)-.092*np.clip(np.asarray(r)/.367,0,2)**1.35+.018*ss((np.asarray(r)-.31)/.06); perisai_bundar(KS,.367,.0095,zf,'kayu_ukir','kayu_dalam','tepi_kayu',rt=.0070,HG=-.050,nr=40)
simpan('perisai.npy',{n:(x[:4] if n.endswith('__kayu_ukir') else x[:3]) for n,x in KS.hasil().items()}); jumlah(KS.hasil())
