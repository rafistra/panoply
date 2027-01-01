# kemeja, celana, jubah brokat berlengan pendek, bot, dan baju rantai -> kain.npy, luar_*.npz
from toolkit import *
jubah('kemeja','kain_kemeja',kelim=-.940,kerah='bulat',bahan_kerah='lis_kemeja',mekar=.012,gelombang=.0060,pita=.016,segitiga=8000,lengan=lambda s,a,no:(.0016+.0012*(1+np.sin(2*pi*s/.045+a)))*ss((s+.004)/.03)-.0036*(1-ss((s+.004)/.03)))
celana('celana','kain_celana',gembung=.006,segitiga=5500)
jubah('jubah','brokat',kelim=-1.170,kerah='silang',bahan_kerah='kain_lis',pita=.026,kelim_pita=.024,mekar=.052,gelombang=.0170,rapat=.0125,tebal=.0080,pendek=.012,lengan=lambda s,a,no:.0062+.0014*(1+np.sin(a*3+no)),segitiga=13000,belah=.05,simpan_ke='luar_jubah.npz')
bot('bot','kulit_bot',atas=-1.265,lis='lis_bot',sol='sol',longgar=.0030)
baju_rantai('rantai','rantai',kelim=-.930,pendek=.085,longgar=.0225,mekar=.064,gelombang=.0120,lengan=.0150,segitiga=15000)
o=simpan_kain(); o['jubah__brokat']=uv_kain(o['jubah__brokat'],.200,6,2); simpan('kain.npy',o); print({n:len(m[2]) for n,m in o.items()})
