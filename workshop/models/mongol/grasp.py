# hitung genggaman sekali saja -> genggam.npy
from my_tools import *
G=dict(busur=rancang(.0158,'busur'),tali=rancang(.0050,'tali',rapat=1),panah=rancang(.0046,'panah',rapat=1))
np.save(D_+'genggam.npy',np.array(G,dtype=object),allow_pickle=True)
