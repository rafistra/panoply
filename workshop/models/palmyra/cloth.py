# tunik wol berlengan panjang, celana berlipat, sepatu -> kain.npy, luar_*.npz
from toolkit import *
jubah('tunik','wol_tunik',kelim=-1.045,kerah='bulat',bahan_kerah='wol_lis',mekar=.022,gelombang=.0130,pita=.016,longgar=.001,kelim_pita=.022,segitiga=12500,lengan=lambda s,a,no:.0040+.0028*(1+np.sin(2*pi*s/.024+1.1*np.sin(a+.6)+.8*no)))
celana('celana','wol_celana',gembung=.012,bawah=-1.535,segitiga=7000); sepatu('sepatu','kulit_sepatu','kulit_lis','sol')
o=simpan_kain(); print({n:len(m[2]) for n,m in o.items()})
