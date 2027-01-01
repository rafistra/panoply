# baju sisik perunggu sebatas bawah lutut berlengan pendek -> zirah.npy, bahu.npy
from toolkit import *
K=Kaku(); KA=Kaku(); rng=np.random.default_rng(9); R=Rompi(jarak=.0070,leher=lambda z:-.146-.34*z,XB=.164,pinggang=.008); YB=-.590; SB=YB-R.YL; YP=-1.030
with antre(): R.alas('zirah__linen_alas',YB-.004,5000,.0050)
# tiga ukuran sisik: 5,5 x 2,4 cm di badan, 4 x 2 cm di lengan, 7,2 x 2,3 cm di rok
atr=dict(bulat=(0.,.34),nv=5,nu=3,rusuk=(0,1,0,1),ol=.16,A=.0013,V=.0025,rng=rng)
n=sisik_badan(K,R,'zirah__sisik',SB,56,8,7,tumpang=.55,dasar=.0014,**atr); print('sisik badan',n)
FB,loB,h=medan_rok(R,YB,kaki=None,bawah=-1.20); RK=Rok(FB,loB,h,YP+.004,YB+.02,ruang=.0034,kembang=.046); print('keliling rok cm',round(RK.keliling(YB)*100),round(RK.keliling(YP+.01)*100)); a=np.linspace(0,2*pi,121)
relief_(K,'zirah__linen_alas',RK.F,RK.N,a,np.linspace(YB-.002,YP+.004,14),-.0014,.0022); n2=sisik_rok(K,RK,'zirah__sisik',YB+.014,YP+.004,10,58,dasar=.0014,tumpang=.58,**atr); print('sisik rok',n2)
tepi_badan(K,R,'zirah__kulit_tepi',YB,r=.0044,off=.0040); a=a[:-1]; tepi_pipa(K,'zirah__kulit_tepi',RK.F(a,0*a+YP+.003)+RK.N(a,0*a+YP+.003)*.0006,.0046)
o={nm:(m_ if 'sisik' in nm else m_[:3]) for nm,m_ in K.hasil().items()}
for nm,m_ in lapis.items(): o[nm]=sambung([o[nm],m_[:3]]) if nm in o else m_[:3]
simpan('zirah.npy',o); jumlah(o)
B=Bahu(R,sudut=106,panjang=.190,mulai=.004); n=sisik_lengan(KA,B,'bahu__sisik',.170,7,20,dasar=.0054,alas='bahu__linen_alas',tepi='bahu__kulit_tepi',tumpang=.5,**atr); print('sisik lengan',n*2)
B_={nm:sambung([(m if 'sisik' in nm else m[:3]),tuple(cermin([m if 'sisik' in nm else m[:3]])[0])]) for nm,m in KA.hasil().items()}; simpan('bahu.npy',B_); jumlah(B_)
