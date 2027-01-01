# kemeja sisik kulit mentah merah dan hijau sampai paha, tanpa lengan, kerah kulit tegak, belahan di tengah punggung -> zirah.npy
from toolkit import *
K=Kaku(); rng=np.random.default_rng(8); R=Rompi(jarak=.0060,leher=lambda z:-.140-.36*z,XB=.172,pinggang=.004); YB=-.585; SB=YB-R.YL; YP=-.850
with antre(): R.alas('zirah__kulit_alas',YB-.004,5000,.0050)
warna=lambda i:'_hijau' if i%3==1 else '_merah'
atr=dict(bulat=(.06,.34),nv=5,nu=3,rusuk=(0,1,0,1),ol=.55,A=.0016,V=.0026,rng=rng)
n=sisik_badan(K,R,'zirah__sisik',SB,76,6,8,tumpang=.55,dasar=.0014,bahan=lambda k,i,c:warna(8+i),**atr); print('sisik badan',n)
FB,loB,h=medan_rok(R,YB,kaki=None,bawah=-1.06); RK=Rok(FB,loB,h,YP+.004,YB+.02,ruang=.0028,kembang=.016); print('keliling rok cm',round(RK.keliling(YB)*100),round(RK.keliling(YP+.01)*100)); a=np.linspace(0,2*pi,121)
relief_(K,'zirah__kulit_alas',RK.F,RK.N,a,np.linspace(YB-.002,YP+.006,10),-.0014,.0022); n2=sisik_rok(K,RK,'zirah__sisik',YB+.012,YP,8,78,dasar=.0014,bahan=lambda i:warna(7-i),**atr); print('sisik rok',n2,'semua',n+n2)
tepi_badan(K,R,'zirah__kulit_merah',YB,r=.0042,off=.0036); a=a[:-1]; tepi_pipa(K,'zirah__kulit_merah',RK.F(a,0*a+YP+.003)+RK.N(a,0*a+YP+.003)*.0010,.0042)
# pita kulit bertingkat merah hijau di atas tepi bawah
f,fn=pita_di(K,'zirah__pita_hias',np.vstack([RK.F(a,0*a+YP+.016),RK.F(a[:1],a[:1]*0+YP+.016)]),np.vstack([RK.N(a,0*a+YP+.016),RK.N(a[:1],a[:1]*0+YP+.016)]),.010,.0044)
# kerah kulit tegak
kerah_tegak(K,'zirah__kulit_kerah',R,.050,tepi='zirah__kulit_merah',longgar=.011)
# belahan di tengah punggung: dua pita kulit berdampingan dan enam ikatan
KZ=Kulit(R.zr,R.lo,R.h); s=np.linspace(SB-.0,float(R.ba(1,np.array(0.)))-.004,26); y2=np.linspace(YB-.006,YP+.006,16)
for sg in(1,-1):
    P1=R.F(1,0*s+sg*.17,s[::-1]); N1=R.N(1,0*s,s[::-1]); P2=RK.F(pi-sg*(0*y2+.065),y2); N2=RK.N(pi+0*y2,y2); P_=np.vstack([P1,P2]); N_=np.vstack([N1,N2]); P_=N.gaussian_filter1d(P_,1.5,axis=0,mode='nearest'); N_=u_(N.gaussian_filter1d(N_,1.5,axis=0,mode='nearest')); pita_di(K,'zirah__kulit_merah',P_,N_,.0085,.0052)
L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P_,axis=0),axis=1))]
for t in np.linspace(.07,.95,7):
    i=int(np.argmin(np.abs(L-t*L[-1]))); p=P_[i]*[0,1,1]+N_[i]*.0066; x=np.array([1.,0,0]); dn=u_(np.cross(x,N_[i])); dn=dn*np.sign(-dn[1]); K.pipa('zirah__tali_kulit',np.array([p+x*q-N_[i]*abs(q)*.06 for q in np.linspace(-.021,.021,9)]),.0024,ns=6)
    for sg in(1,-1): K.pipa('zirah__tali_kulit',np.array([p,p+x*sg*.007+dn*.012+N_[i]*.003,p+x*sg*.010+dn*.030+N_[i]*.002]),.0019,ns=5); K.bola('zirah__tali_kulit',p+x*sg*.0205,.0042,(1,1,.8),1)
    K.bola('zirah__tali_kulit',p+N_[i]*.001,.0040,1.,1)
# ikatan kulit di kedua bahu
for sg in(1,-1):
    x0=sg*.112; c0=float(np.interp(sg*.118,np.array([float(R.F(0,np.array(c),np.array(.15))[0]) for c in np.linspace(-3,3,61)]),np.linspace(-3,3,61))); s1=np.linspace(float(R.ba(0,np.array(c0)))-.050,float(R.ba(0,np.array(c0)))+.004,9); s2=np.linspace(float(R.ba(1,np.array(c0)))+.004,float(R.ba(1,np.array(c0)))-.040,8); Pq=np.concatenate([R.F(0,0*s1+c0,s1),R.F(1,0*s2+c0,s2)]); Pq=KZ.tempel(Pq,.0042); Pq=N.gaussian_filter1d(Pq,1.2,axis=0,mode='nearest'); pita_di(K,'zirah__kulit_merah',Pq,KZ.n(Pq),.0150,.0034); q=Pq[1]; nq=KZ.n(q); K.bola('zirah__tali_kulit',q+nq*.0050,.0062,(1.2,1,.7),1)
o={nm:(m_ if 'sisik' in nm or 'hias' in nm else m_[:3]) for nm,m_ in K.hasil().items()}
for nm,m_ in lapis.items(): o[nm]=sambung([o[nm],m_[:3]]) if nm in o else m_[:3]
simpan('zirah.npy',o); jumlah(o)
