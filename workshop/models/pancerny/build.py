# Penunggang kuda pancerny sekitar 1670 menurut manekin Muzeum Wojska Polskiego: misiurka, rantai, karwasz, kalkan
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/eastern/kit.py').read(),'eastern/kit.py','exec'))
Z=Zirah('pancerny'); K=Z.K
Z.bahan('rantai','rantai_gelap','baja','besi','besi_tempa','perak','linen','kulit_sabuk','tali_kulit','sol','gagang','tanduk','urat','tali_busur','bulu_panah','kayu_panah','kayu','papan','tali_pegangan','tepi_sepatu','tepi_perisai','rambut_kepala',kulit_bot='kulit #b08a3c',wol_celana='wol #34405c',zupan='wol_halus #94292b',emas_sepuh='emas #cf9f45',tali_terang='kulit #c9b48a',kulit='kulit #6a2c22',kulit_sarung='kulit #211b1b',topi='wol_halus #6e2224',anyam_a='sutra #9a2c2a',anyam_b='sutra #356b66',anyam_c='sutra #d0a94a')
Z.celana('celana','wol_celana',bawah=-1.42,prof=((-.72,.006),(-.95,.009),(-1.10,.008),(-1.24,.004),(-1.42,.0015)))
Z.sepatu('bot','kulit_bot',tinggi=.285,tepi='tepi_sepatu',longgar=.003)
Z.baju('zupan','zupan',hem=-1.13,lengan=ALL-.008,tebal=.0062,longgar=.002,lengan_prof=[(0,.003),(.25,.004),(.42,.002),(ALL,.001)],kibar=.044,lipat=.026,leher=-.098,ikat=-.590,belah=[('depan',-.80)])
Z.baju('rantai','rantai',hem=-.900,lengan=.330,tebal=.0052,longgar=.003,lengan_prof=[(0,.005),(.22,.007),(.33,.009)],kibar=.032,lipat=.010,leher=-.122,ikat=-.590,belah=[('depan',-.76)],n=26000)
Z.pelindung_lengan('lengan','besi',x0=-.045,sudut=100,siku=.030,tali='tali_kulit',tepi=.0018,jns_tepi='emas_sepuh',dalam='besi',relief=lambda a,x:.0026*np.exp(-(a/.07)**2)+.0010*np.cos(a*22)*np.cos(x*60))
Z.sabuk('sabuk','kulit_sabuk',y=-.594,w=.0140,logam='emas_sepuh',keping=14,ujung=.18)
Z.rambut(janggut=False,nm='rambut')
H=Helm(Z,AX=.0970,AF=.1140,AB=.1160,Yb=.062,Yt=.142,profil=[(0,1),(.20,.965),(.42,.86),(.64,.68),(.83,.45),(.95,.22),(1,.04)]); E='emas_sepuh'
H.kubah('baja',lapis='topi'); H.pita_datar(E,0,.17,teb=.0011,tepi=E); H.puncak(E,((0,.010),(.003,.008),(.007,.004),(.010,.0006))); H.tirai('rantai_gelap',rb=.158,mk=.05,buka=40,cincin='besi_tempa',n=15000)
LB=.78; lb=[(0,.0160),(.4,.0158),(.76,.0155),(.82,.0175),(.94,.0110),(1,.0005)]
KP=Kaku(); g=sarung_pedang(KP,LB,lb,RC=1.50,logam='emas_sepuh',gelang=(.10,.36),nm='sabel',gelang_h=.013); palang_pedang(KP,'sabel__emas_sepuh',.012,L=.055,h=.0050,t=.0070); gagang_pedang(KP,'sabel__gagang',w=.0125,t=.0090); bonggol(KP,'sabel__emas_sepuh',-.044,'kacang',r=.0140,t=.0080); Z.gantung(KP,g,sisi=1,logam='emas_sepuh')
KB=Kaku(); g=wadah_busur(KB,L=.50,w0=.100,t=.020,lengkung=.035,hias='emas_sepuh'); Z.gantung(KB,g,sisi=1,pit=(26,32,38),yaw=(-6,0,6),zz=(-.11,-.08,-.05),tali_w=.0060)
KW=Kaku(); g=tabung_panah(KW,L=.56,w0=.046,w1=.072); Z.gantung(KW,g,sisi=-1,pit=(44,50,56),yaw=(-6,0,6),zz=(-.03,0,.03),tali_w=.0060)
T=Kaku(); tongkat(T,'palu',-.20,.52,.0120,.0110,bahan='kayu'); bubut(T,'palu__besi_tempa',[-.205,-.203,-.165,-.163],[.0006,.0140,.0138,.0118],16); bubut(T,'palu__besi_tempa',[.470,.472,.540,.548,.556],[.0112,.0150,.0150,.0100,.0006],16)
e=np.linspace(0,1,16); T.pipa('palu__besi_tempa',np.stack([-(.010+.120*e),.508-.032*e**2,0*e],1),np.interp(e,[0,.15,.6,1],[.0120,.0095,.0070,.0008]),ns=8); q=Kaku(); q.loft('palu__besi_tempa',[0,.012,.030,.034,.046,.048],0.,[.0100,.0095,.0110,.0160,.0160,.0140],[.0100,.0095,.0110,.0160,.0160,.0140],nj=12,pang=4.); [T.tambah(n,(np.asarray(m[0])@np.array([[0,-1.,0],[1,0,0],[0,0,1]])+[.010,.508,0],np.asarray(m[1])@np.array([[0,-1.,0],[1,0,0],[0,0,1]]))+tuple(m[2:])) for n,m in q.hasil().items()]
S=Kaku(); dl,bl,zf=kalkan(S,.285,.058,pola=lambda i:'anyam_b' if i in(1,2,22,23) else 'anyam_c' if i in(0,21) else 'anyam_a',bahan=('anyam_a','anyam_b'),umbo='emas_sepuh',ur=.070,uh=.034)
for k in range(8):
    a=k*np.pi/4; e_=np.linspace(0,1,15); th=a+.34*np.sin(e_*np.pi*1.5); r=.082+.140*e_; S.pipa('perisai__anyam_b',np.stack([r*np.sin(th),r*np.cos(th),zf(r)+.0050],1),.0024,ns=5)
    for j,(r_,o_) in enumerate(((.118,.26),(.165,-.16),(.215,.10))): c=np.array([r_*np.sin(a+o_),r_*np.cos(a+o_),zf(r_)+.0052]); [S.bola('perisai__anyam_c',c+[.0080*np.sin(b),.0080*np.cos(b),0],.0048,(1,1,.5),1) for b in np.arange(5)*2*np.pi/5]; S.bola('perisai__anyam_b',c,.0040,(1,1,.7),1)
Z.ikut=dict(rambut='helm')
Z.selesai(['celana','bot','zupan','rantai','lengan','sabuk','helm','sabel','wadah','panah','palu','perisai'],'helm',kanan=dict(K=T,grup='palu',nama='palu',r=.0120,titik=(-.36,-.60,.25),poros=(-.18,1.,.45),mata=(0,-.4,1.)),perisai=dict(K=S,dalam=dl,belakang=bl,HZ=[0,0,-.046],r=.0098))
