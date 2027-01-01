# Penunggang kuda Khaganat Khazar sekitar 800 menurut makam Kazazovo 106: baju rantai selutut dengan lidah leher, sabel, kapak, tabung panah
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/eastern/kit.py').read(),'eastern/kit.py','exec'))
Z=Zirah('khazar'); K=Z.K
Z.bahan('rantai','baja','besi','besi_gelap','besi_tempa','perak','kulit_sabuk','tali_kulit','kulit_sarung','sol','kayu','gagang','kulit','tepi_sepatu','bulu_panah','kayu_panah','rambut_kepala',linen_kaftan='linen #e0d6bf',sutra_tepi='sutra #a5382f',kulit_bot='kulit #262120',linen_celana='linen #b9a984',kayu_kapak='kayu #7a5632')
Z.celana('celana','linen_celana',bawah=-1.40,prof=((-.72,.010),(-.95,.020),(-1.10,.018),(-1.22,.008),(-1.40,.002)))
Z.sepatu('bot','kulit_bot',tinggi=.285,tepi='sutra_tepi',tepi_w=.011,longgar=.002)
Z.baju('kaftan','linen_kaftan',hem=-1.12,lengan=ALL-.012,longgar=.003,lengan_prof=[(0,.004),(.25,.005),(.42,.003),(ALL,.0015)],kibar=.036,lipat=.022,kerah=.010,leher=-.116,buka='samping',tepi='sutra_tepi',tepi_w=.010,tepi_di=('hem','lengan','buka','leher'),belah=[('belakang',-.85)],ikat=-.590)
Z.baju('rantai','rantai',hem=-1.06,lengan=.265,tebal=.0052,longgar=.005,lengan_prof=[(0,.006),(.22,.010),(.28,.014)],kibar=.034,lipat=.014,ikat=-.590,belah=[('depan',-.72),('belakang',-.72)],leher=-.110,n=27000)
q=np.linspace(-1,1,13); U=np.minimum(Z.B,.2)      # lidah rantai penutup leher, dilipat dari kanan ke kiri
def F(a,b):
    a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); t=-.25+.62*a; y=-.180+.055*b-.02*a; d=np.stack([np.sin(t),0*t,np.cos(t)],-1); c=np.stack([0*t,y,0*t-.03],-1); r=radius(U,Z.lo,Z.h,c.reshape(-1,3),d.reshape(-1,3),.25).reshape(t.shape); r=N.gaussian_filter(r,1.) if r.ndim==2 else r; return c+d*(r+.004)[...,None]
K.lembar('lidah__rantai',F,np.linspace(-1,1,25),np.linspace(-1,1,13),0.,.0040,lambda Q:(Q-[0,0,-.03])*[1,0,1]); K.pipa('lidah__tali_kulit',F(np.array([.93,.97,.99]),np.array([.85,.95,1.25]))+[0,0,.004],.0018,ns=5)
Z.sabuk('sabuk','kulit_sabuk',y=-.590,w=.0090,logam='perak',keping=16,ujung=.20,jns_keping='kotak')
for t in(-.95,-.70,.62,.88): Z._juntai('sabuk__kulit_sabuk',t,-.597,-.71,.0050,.0052); Z._juntai('sabuk__perak',t,-.690,-.712,.0046,.0060,.0040)
Z.rambut(janggut=True)
H=Helm(Z,AX=.1010,AF=.1200,AB=.1220,Yb=.020,Yt=.196,profil=[(0,1),(.15,.975),(.35,.87),(.55,.69),(.75,.44),(.90,.19),(1,.04)])
H.kubah('besi'); H.pita_tegak('besi',4,.0125,.0070,.05,.97,teb=.0010,fase=np.pi/4,paku_='besi_tempa',jarak=.020,nm='sambungan'); H.pita_datar('besi',0,.115,paku_='besi_tempa',jarak=.026); H.puncak('besi',((0,.013),(.004,.010),(.012,.0050),(.030,.0035),(.040,.0005))); H.tirai('rantai',rb=.146,mk=.05,buka=54,cincin='besi_tempa')
LB=.72; lb=[(0,.0180),(.4,.0165),(.78,.0150),(.84,.0158),(.95,.0100),(1,.0005)]
KP=Kaku(); g=sarung_pedang(KP,LB,lb,RC=2.1,logam='perak',gelang=(.10,.36),nm='sabel',gelang_h=.013,ujung=.055); palang_pedang(KP,'sabel__besi',.012,L=.045,h=.0055,t=.0070,ujung=1.3); gagang_pedang(KP,'sabel__gagang',w=.0125,t=.0090,lilit=0); bonggol(KP,'sabel__perak',-.044,'kacang',r=.0135,t=.0075)
Z.gantung(KP,g,sisi=1,logam='perak')
KW=Kaku(); g=tabung_panah(KW,L=.62,w0=.050,w1=.072); Z.gantung(KW,g,sisi=-1,pit=(44,50,56),yaw=(-6,0,6),zz=(-.03,0,.03))
T=Kaku(); kapak(T,'kapak',yk=.56,YP=-.33,r=.0125,logam='besi',kayu='kayu_kapak',depan=.115,atas=.030,bawah=.034,leher=.013,belakang=.060)
Z.ikut=dict(janggut='rantai',lidah='rantai')
Z.selesai(['celana','bot','kaftan','rantai','sabuk','helm','sabel','panah','kapak'],'helm',kanan=dict(K=T,grup='kapak',nama='kapak',r=.0125,titik=(-.36,-.60,.24),poros=(-.14,1.,.50),mata=(0,-.4,1.)))
