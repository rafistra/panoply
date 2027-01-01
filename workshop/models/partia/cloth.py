# tunik, celana, sepatu, dan baju rantai sampai pangkal paha -> kain.npy, luar_*.npz
from toolkit import *
jubah('tunik','wol_tunik',kelim=-.880,kerah='bulat',bahan_kerah='wol_lis',mekar=.012,gelombang=.0060,pita=.018,segitiga=9000,lengan=lambda s,a,no:.0016+.0012*(1+np.sin(2*pi*s/.026+a)))
baju_rantai('rantai','rantai',kelim=-.930,pendek=-.055,longgar=.0150,mekar=.018,lengan=.0056,segitiga=17000)
celana('celana','wol_celana',gembung=.006,bawah=-1.535,segitiga=6500); sepatu('sepatu','kulit_sepatu','kulit_lis','sol')
o=simpan_kain(); print({n:len(m[2]) for n,m in o.items()})
