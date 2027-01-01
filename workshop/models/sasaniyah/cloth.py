# tunik panjang bermedali, celana, bot, dan baju rantai -> kain.npy, luar_*.npz
from toolkit import *
jubah('tunik','kain_medali',kelim=-1.105,kerah='bulat',bahan_kerah='pita_emas',mekar=.022,gelombang=.0120,pita=.022,kelim_pita=.028,segitiga=12000,lengan=lambda s,a,no:.0024+.0010*(1+np.sin(2*pi*s/.05+a)))
baju_rantai('rantai','rantai',kelim=-.915,pendek=-.060,longgar=.0150,mekar=.026,gelombang=.0125,lengan=.0062,segitiga=17000)
celana('celana','kain_celana',gembung=.010,segitiga=5500); bot('bot','kulit_bot',atas=-1.300,lis='lis_bot',sol='sol',longgar=.0030,celana_masuk=False)
o=simpan_kain(); o['tunik__kain_medali']=uv_kain(o['tunik__kain_medali'],.20,6,2); simpan('kain.npy',o); print({n:len(m[2]) for n,m in o.items()})
