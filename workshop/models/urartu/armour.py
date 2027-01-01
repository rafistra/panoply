# baju sisik perunggu sampai pinggul, lengan pendek bersisik, sabuk perunggu lebar bergambar -> zirah.npy, bahu.npy
from toolkit import *
K=Kaku(); KA=Kaku(); rng=np.random.default_rng(6); R=Rompi(jarak=.0060,leher=lambda z:-.148-.32*z,XB=.160,pinggang=.008); YB=-.585; SB=YB-R.YL
with antre(): R.alas('zirah__kain_dalam',YB-.004,5000,.0050)
# sisik 5,2 x 1,8 cm; baris atas menindih baris bawah
atr=dict(bulat=(0.,.22),nv=5,rusuk=(0,1,0,1),ol=.14,A=.0013,V=.0024,rng=rng); n=sisik_badan(K,R,'zirah__sisik',SB,58,5,5,tumpang=.45,dasar=.0012,**atr); print('sisik badan',n)
FB,loB,h=medan_rok(R,YB,kaki='luar_kaki.npz'); RK=Rok(FB,loB,h,-.765,YB+.02,ruang=.0026,kembang=.014); print('keliling rok cm',round(RK.keliling(YB)*100),round(RK.keliling(-.76)*100)); a=np.linspace(0,2*pi,121)
relief_(K,'zirah__kain_dalam',RK.F,RK.N,a,np.linspace(YB-.002,-.757,10),-.0014,.0022); n2=sisik_rok(K,RK,'zirah__sisik',YB-.004,-.760,5,60,dasar=.0012,**atr); print('sisik rok',n2)
tepi_badan(K,R,'zirah__kulit_tepi',YB,r=.0040,off=.0032); a=a[:-1]; tepi_pipa(K,'zirah__kulit_tepi',RK.F(a,0*a-.7575)+RK.N(a,0*a-.7575)*.0006,.0036)
# sabuk perunggu 12 cm: empat bidang bergambar, lis kulit di kedua tepi, dua gelang dan tali di belakang
D_=awan_titik(*K.hasil().values(),h=.004); c,nn,L=lingkar(D_[np.abs(D_[:,0])<.26],np.array([0,-.560,0]),[0,1.,0],.118,off=.0030,ikut=.35); m=len(c); i0=int(np.argmax(c[:,2])); c=np.roll(c,-i0-m//8,0); nn=np.roll(nn,-i0-m//8,0); f,fn=sabuk(K,'sabuk__kulit_sabuk',c,nn,.120,.0018)
for j in range(4): relief_(K,'sabuk__sabuk_gambar',f,fn,np.linspace(j*m/4,(j+1)*m/4,46),np.linspace(.965,-.965,6),.0018,.0012)
for b in(-.97,.97): i=np.arange(m)*1.; K.pipa('sabuk__perunggu',f(i,0*i+b)+fn(i,0*i+b)*.0026,.0024,True,ns=6)
print('sabuk cm',round(L*100)); ib=int(np.argmin(c[:,2]))
for b in(-.5,0,.5): p=f(np.array(ib*1.),np.array(b)); q=fn(np.array(ib*1.),np.array(b)); t=u_(c[ib+1]-c[ib-1]); [gelung(K,'sabuk__perunggu',p+t*s*.020+q*.0052,t,np.array([0,1.,0]),.0068,.0068,r=.0016) for s in(-1,1)]; K.pipa('sabuk__tali_bot',np.array([p+t*s*.020+q*.0080 for s in np.linspace(-1,1,6)]),.0022,ns=6)
o={nm:(m_ if 'sisik' in nm or 'gambar' in nm else m_[:3]) for nm,m_ in K.hasil().items()}
for nm,m_ in lapis.items(): o[nm]=sambung([o[nm],m_[:3]]) if nm in o else m_[:3]
simpan('zirah.npy',o); jumlah(o)
B=Bahu(R,sudut=100,panjang=.170,mulai=.004); n3=sisik_lengan(KA,B,'bahu__sisik',.145,4,18,dasar=.0050,alas='bahu__kain_dalam',tepi='bahu__kulit_tepi',**atr); print('sisik lengan',n3*2,'semua',n+n2+n3*2)
B_={nm:sambung([(m_ if 'sisik' in nm else m_[:3]),tuple(cermin([m_ if 'sisik' in nm else m_[:3]])[0])]) for nm,m_ in KA.hasil().items()}; simpan('bahu.npy',B_); jumlah(B_)
