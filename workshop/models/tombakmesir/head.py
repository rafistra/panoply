# rambut pendek tebal yang menutup telinga -> kepala.npy
from toolkit import *
K=Kaku(); KR=rambut(K,'kabuto_rambut__rambut',[(0,.066),(.55,.062),(.86,.050),(.98,.010),(1.06,-.060),(1.5,-.070),(2.2,-.078),(3.15,-.082)],tebal=.0150,baris=.0135,lebar=.0115,tinggi=.0036,h=.0021,segitiga=20000)
m=K.hasil()['kabuto_rambut__rambut']; v,n,f=m[:3]; c=v[f].mean(1); atas=c[:,1]>.055; o={}
for nm,k in(('kabuto_atas__rambut',atas),('kabuto_sisi__rambut',~atas)): u,g=np.unique(f[k],return_inverse=True); o[nm]=(v[u],n[u],g.reshape(-1,3))
simpan('kepala.npy',o); jumlah(o)
