# tunik wol berlengan panjang sampai di bawah lutut dan sepatu kulit rendah -> kain.npy, kaki.npy, luar_*.npz
from toolkit import *
jubah('tunik','wol_tunik',kelim=-1.170,kerah='bulat',bahan_kerah='wol_lis',mekar=.040,gelombang=.0120,pita=.014,longgar=.0015,segitiga=12500,lengan=lambda s,a,no:.0060+.0016*(1+np.sin(a*5+1.3*no)))
sepatu('sepatu','kulit_sepatu','tepi_sepatu','sol')
o=simpan_kain(); K=Kaku()
P_,N_,a=garis_kelim(-1.160,150); tepi_pipa(K,'tunik__wol_lis',P_+N_*.0006,.0040); rumbai(K,'tunik__wol_lis',P_+[0,-.005,0],N_,.026,r=.0024)
P_,N_,_=garis_kelim(-1.138,120); tepi_pipa(K,'tunik__wol_biru',P_+N_*.0006,.0026)
for n,m in K.hasil().items(): o[n]=sambung([o[n][:3],m[:3]]) if n in o else m[:3]
simpan('kain.npy',o); jumlah(o)
