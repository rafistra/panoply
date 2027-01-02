# rambut disisir dan eboshi lipat bertali dagu -> kepala.npy
from toolkit import *
k=Kaku(); rambut(k,sanggul=False); E,_=samurai_lama('eboshi'); print({n:(len(m[2]),np.asarray(m[0]).min(0).round(3),np.asarray(m[0]).max(0).round(3)) for n,m in E.items()}); D={n:m[:3] for n,m in k.hasil().items()}|E; simpan('kepala.npy',D); jumlah(D)
