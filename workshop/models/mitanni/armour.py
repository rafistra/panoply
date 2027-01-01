# baju sisik perunggu sampai lutut berlengan pendek, kerah tegak melebar, tepi merah dan biru -> zirah.npy, bahu.npy
from toolkit import *
K=Kaku(); KA=Kaku(); rng=np.random.default_rng(6); R=Rompi(jarak=.0070,leher=lambda z:-.142-.34*z,XB=.164,pinggang=.008); YB=-.590; SB=YB-R.YL; YP=-1.065
with antre(): R.alas('zirah__kulit_alas',YB-.004,5000,.0050)
# sisik badan 10,8 x 4,3 cm berujung bulat; sisik lengan 5 x 3 cm
atr=dict(bulat=(0.,.26),nv=5,nu=3,rusuk=(0,1,0,1),ol=.16,A=.0015,V=.0028,rng=rng); MM=[None,0]
n=sisik_badan(K,R,'zirah__sisik',SB,36,6,4,tumpang=.62,dasar=.0014,**atr); print('sisik badan',n)
FB,loB,h=medan_rok(R,YB,kaki=None,bawah=-1.20); RK=Rok(FB,loB,h,YP+.004,YB+.02,ruang=.0034,kembang=.050); print('keliling rok cm',round(RK.keliling(YB)*100),round(RK.keliling(YP+.01)*100)); a=np.linspace(0,2*pi,121)
relief_(K,'zirah__kulit_alas',RK.F,RK.N,a,np.linspace(YB-.002,YP+.004,14),-.0014,.0022); n2=sisik_rok(K,RK,'zirah__sisik',YB+.014,YP+.004,9,36,dasar=.0014,tumpang=.62,**atr); print('sisik rok',n2)
tepi_badan(K,R,'zirah__kulit_merah',YB,r=.0042,off=.0040); a=a[:-1]
for y,nm,r in((YP+.002,'zirah__kulit_merah',.0046),(YP-.007,'zirah__wol_biru',.0042),(YP-.015,'zirah__kulit_merah',.0042)): y_=max(y,YP+.0025); tepi_pipa(K,nm,RK.F(a,0*a+y_)+RK.N(a,0*a+y_)*.0004+[0,y-y_,0],r)
# kerah tegak berlapis perunggu, tepi merah
kerah_tegak(K,'kerah__perunggu_kerah',R,.058,tepi='kerah__kulit_merah',longgar=.013,depan=.062)
o={nm:(m_ if 'sisik' in nm else m_[:3]) for nm,m_ in K.hasil().items()}
for nm,m_ in lapis.items(): o[nm]=sambung([o[nm],m_[:3]]) if nm in o else m_[:3]
simpan('zirah.npy',o); jumlah(o)
B=Bahu(R,sudut=106,panjang=.200,mulai=.004); n=sisik_lengan(KA,B,'bahu__sisik_kecil',.182,6,15,dasar=.0054,alas='bahu__kulit_alas',tepi='bahu__kulit_merah',tumpang=.55,**(atr|dict(ol=.14))); print('sisik lengan',n*2)
B_={nm:sambung([(m if 'sisik' in nm else m[:3]),tuple(cermin([m if 'sisik' in nm else m[:3]])[0])]) for nm,m in KA.hasil().items()}; simpan('bahu.npy',B_); jumlah(B_)
