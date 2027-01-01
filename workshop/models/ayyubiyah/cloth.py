# tunik, baju rantai panjang, baju kain berlapis di atasnya, celana, dan bot -> kain.npy, luar_*.npz
from toolkit import *
jubah('tunik','linen',kelim=-.960,kerah='bulat',bahan_kerah='linen_lis',mekar=.012,gelombang=.0060,pita=.016,segitiga=7000,lengan=lambda s,a,no:.0012+.0010*(1+np.sin(2*pi*s/.05+a)))
celana('celana','kain_celana',gembung=.010,segitiga=5000); bot('bot','kulit_bot',atas=-1.260,lis='lis_bot',sol='sol',longgar=.0030,celana_masuk=False)
baju_rantai('rantai','rantai',kelim=-1.085,longgar=.0135,mekar=.024,gelombang=.0110,lengan=.0042,segitiga=17000,simpan_ke='luar_rantai.npz')
jubah('kazaghand','sutra_lajur',kelim=-1.050,kerah='silang',bahan_kerah='kain_lis',pita=.024,kelim_pita=.022,mekar=.036,gelombang=.0120,rapat=.0235,tebal=.0090,pendek=-.020,lengan=lambda s,a,no:.0165+.0030*ss((s+.10)/.12),segitiga=15000)
o=simpan_kain(); o['kazaghand__sutra_lajur']=uv_kain(o['kazaghand__sutra_lajur'],.175,6,2); simpan('kain.npy',o); print({n:len(m[2]) for n,m in o.items()})
