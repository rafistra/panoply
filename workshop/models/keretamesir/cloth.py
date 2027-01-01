# tunik linen putih selutut berlengan pendek dan sandal anyaman -> kain.npy, kaki.npy, luar_*.npz
from toolkit import *
jubah('tunik','linen',kelim=-1.045,kerah='bulat',bahan_kerah='linen_pita',mekar=.024,gelombang=.0120,pita=.012,longgar=.002,pendek=.085,segitiga=10500,lengan=lambda s,a,no:.0075+.0024*(1+np.sin(a*6+1.3*no)))
K=Kaku(); sandal(K,'sandal','anyaman','tali_daun',silang=1)
o=simpan_kain(); H={n:sambung([m[:3],tuple(cermin([m[:3]])[0])]) for n,m in K.hasil().items()}
for n,m in H.items(): o[n]=sambung([o[n][:3],m]) if n in o else m
simpan('kain.npy',o); jumlah(o)
