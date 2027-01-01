# rambut ikal tebal yang menutup telinga -> kepala.npy
from toolkit import *
K=Kaku(); rambut(K,'kabuto_rambut__rambut',[(0,.066),(.5,.060),(.82,.045),(.98,-.010),(1.10,-.082),(1.5,-.094),(2.2,-.100),(3.15,-.104)],tebal=.0150,baris=.0205,lebar=.0220,tinggi=.0078,h=.0023,lancip=False,segitiga=24000)
m=K.hasil()['kabuto_rambut__rambut']; v,n,f=m[:3]; c=v[f].mean(1); atas=c[:,1]>.055; o={}
for nm,k in(('kabuto_atas__rambut',atas),('kabuto_sisi__rambut',~atas)): u,g=np.unique(f[k],return_inverse=True); o[nm]=(v[u],n[u],g.reshape(-1,3))
simpan('kepala.npy',o); jumlah(o)
