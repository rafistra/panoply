# Pemanah Hamia menurut batu Housesteads: tunik panjang tanpa zirah, helm kerucut, tabung panah bertudung, pisau kepala burung, parang, busur komposit
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/roman/kit.py').read(),'roman/kit.py','exec'))
Z=Zirah('hamia'); K=Z.K
Z.bahan('besi','besi_tempa','perunggu','perunggu_terang','linen','kulit_sabuk','tali_kulit','tepi_sepatu','sol','rantai','kayu_gagang','tulang_gagang','kulit_sarung','tali_busur','urat','tanduk','gading','bulu_panah','kayu_panah',kulit_bot='kulit #4a3020',wol_tunik='wol_halus #ddd4bd',kulit_tabung='kulit #6e3d28',kulit_pelindung='kulit #6b4a2e')
Z.sepatu_tali('sepatu','kulit_bot',tinggi=.085)
Z.tunika(hem=-.985,lengan=.50,lengan_prof=[(0,.006),(.20,.008),(.36,.005),(.50,.003)],ikat=-.625)
Z.cingulum('sabuk',logam='perunggu',n=0,y=-.628,w=.0250)
Z.pelindung_lengan('lengan','kulit_pelindung',x0=.060,x1=.200,sudut=112,teb=.0030,tepi=.0016,tali='tali_kulit',lancip=0.); Z.satu_sisi(('lengan__',),1)
H=Helm(Z,AX=.1000,AF=.1180,AB=.1210,Yb=.036,Yt=.232,pang=2.05,profil=[(0,1),(.12,.970),(.30,.860),(.50,.680),(.70,.455),(.86,.240),(.95,.110),(1,.03)]); H.kubah('perunggu_terang',gulung=.0018)
H.pita_datar('perunggu_terang',f0=.0,f1=.150,teb=.0012,nm='dahi',mutiara='perunggu_terang'); [H.baris_bintil('perunggu_terang',f,jarak=.0070,r=.0016,nm='dahi',urut=20,o=.0026) for f in(.035,.115)]
H.puncak('perunggu_terang',profil=((0,.0105),(.003,.0110),(.007,.0070),(.030,.0055),(.038,.0060),(.042,.0035),(.043,.0006)))
H.tirai('rantai',rb=.118,buka=78.,turun=.0,pusat=-.100); H.pipi('perunggu_terang',panjang=.118,engsel='perunggu',**PIPI_DAUN)
KD=Kaku(); g=sarung_pedang(KD,.24,[(0,.0190),(.7,.0200),(.92,.0120),(1,.0010)],kulit='kulit_sarung',logam='perunggu',gelang=(.030,.100),ujung=.030,nm='belati',gelang_h=.006); gagang_burung(KD,'belati__tulang_gagang'); palang_pedang(KD,'belati__perunggu',.010,L=.022,h=.0040,t=.0085); Z.gantung(KD,g,sisi=-1,pit=(78,84),zz=(-.01,.03,.06))
KT=Kaku(); L=.60; R=.045; y=np.linspace(0,L,12); bubut(KT,'panah__kulit_tabung',np.r_[-.090,-.088,-.060,-.006,-.004,y,L+.002,L+.003],np.r_[.0008,.0060,.020,R*1.10,R*1.10,0*y+R,R*.6,.0008],28)
for c in(-.006,.016,.30,.56): bubut(KT,'panah__tali_kulit',c+np.array([-.008,-.0078,.0078,.008]),[R*1.02,R*1.09,R*1.09,R*1.02],28)
def punggung(K2,pusat,miring,rebah_=3.,jarak=.008):      # tabung di punggung, mulutnya di atas bahu kanan
    A=np.concatenate([titik_permukaan(m[0],m[2],.006) for m in K2.hasil().values()]); R_=sumbu([1.,0,0],rebah_)@sumbu([0,0,1.],miring)@np.diag([1.,-1,-1]); U=np.minimum(np.minimum(Z.B,Z.L),.2)
    for z in np.arange(-.10,-.40,-.003):
        T=np.array([pusat[0],pusat[1],z]); q=A@R_.T+T
        if sampel(U,Z.lo,Z.h,q).min()>jarak: break
    for n,m in K2.hasil().items(): K.tambah(n,putar(m,R_,T))
    return lambda p:np.asarray(p,float)@R_.T+T
pk=punggung(KT,(-.110,-.130),-17.); Z.tali_penuh('panah','tali_kulit',[-.095,-.180,-.015],*[Z.Sb(a,0.,.0) for a in(W(93),W(99))],w=.0125)
for y0,xx in((.06,.0),(.50,.0)): a=pk([0,y0,0]); F=Z.muka_badan(-1); b=F(np.array([a[0]]),np.array([a[1]]),.004)[0]; K.pipa('panah__tali_kulit',np.array([a,b]),.0050,ns=6)
B=Kaku(); busur(B,'busur',T=.625,lekuk=.140,kuk=.075,kayu='tanduk',ikat='urat',tali='tali_busur')
T=Kaku(); GP=.055; tongkat(T,'kapak',-.085,.062,.0125,.0118,bahan='kayu_gagang'); bubut(T,'kapak__besi_tempa',[.050,.052,.078,.080],[.0120,.0150,.0140,.0100],14)
lb=np.array([(-.010,.070),(.016,.070),(.024,.110),(.026,.170),(.030,.210),(.046,.240),(.070,.246),(.082,.232),(.078,.262),(.052,.276),(.016,.268),(-.010,.235),(-.018,.170),(-.016,.110)]); _keping_ms(T,'kapak__besi_tempa',halus_garis(lb,5,True),-.0022,.0022,lambda Q:Q,.0016)
Z.selesai(['sepatu','tunik','sabuk','lengan','helm','belati','panah','kapak','busur'],'panah',kanan=dict(K=T,grup='kapak',nama='parang',r=.0125,titik=(-.34,-.62,.24)),kiri=dict(K=B,grup='busur',nama='busur',r=.0140,titik=(.40,-.60,.24),poros=(.05,1,.16),mata=(1,0,-.25)))
