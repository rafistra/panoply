# wig pendek berlapis ikal yang menutup telinga -> kepala.npy
from toolkit import *
K=Kaku(); rambut(K,'kabuto_rambut__rambut',[(0,.058),(.50,.056),(.84,.044),(.96,-.010),(1.10,-.076),(1.5,-.080),(2.2,-.072),(3.15,-.066)],tebal=.0195,baris=.0165,lebar=.0105,tinggi=.0046,h=.0021,segitiga=22000)
m=K.hasil()['kabuto_rambut__rambut']; v,n,f=m[:3]; c=v[f].mean(1); atas=c[:,1]>.050; o={}
for nm,k in(('kabuto_atas__rambut',atas),('kabuto_sisi__rambut',~atas)): u,g=np.unique(f[k],return_inverse=True); o[nm]=(v[u],n[u],g.reshape(-1,3))
simpan('kepala.npy',o); jumlah(o)
