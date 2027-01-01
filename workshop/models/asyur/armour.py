# baju sisik besi sepinggang berlengan pendek, sabuk kulit lebar berpelat perunggu -> zirah.npy, bahu.npy
from toolkit import *
K=Kaku(); KA=Kaku(); rng=np.random.default_rng(4); R=Rompi(jarak=.0060,leher=lambda z:-.148-.32*z,XB=.160,pinggang=.010); YB=-.640; SB=YB-R.YL
with antre(): R.alas('zirah__kulit_dalam',YB-.004,5200,.0050)
# lempeng 6,4 x 2,7 cm berujung bulat di atas, disatukan jahitan silang di tengah; baris bawah menindih baris di atasnya
atr=dict(bawah_luar=False,bulat=(.30,0.),nv=5,rusuk=(1,0,0,1),ol=.16,A=.0014,V=.0026,rng=rng)
n=sisik_badan(K,R,'zirah__sisik_besi',SB,46,6,4,tumpang=.55,dasar=.0012,**atr); print('sisik badan',n)
tepi_badan(K,R,'zirah__kulit_tepi',YB,r=.0044,off=.0034)
o={nm:(m if 'sisik' in nm else m[:3]) for nm,m in K.hasil().items()}
for nm,m in lapis.items(): o[nm]=m[:3]
simpan('zirah.npy',o); jumlah(o)
B=Bahu(R,sudut=104,panjang=.190,mulai=.004); n=sisik_lengan(KA,B,'bahu__sisik_besi',.168,4,15,dasar=.0050,alas='bahu__kulit_dalam',tepi='bahu__kulit_tepi',tumpang=.0,**atr); print('sisik lengan',n*2)
B_={nm:sambung([(m if 'sisik' in nm else m[:3]),tuple(cermin([m if 'sisik' in nm else m[:3]])[0])]) for nm,m in KA.hasil().items()}; simpan('bahu.npy',B_); jumlah(B_)
