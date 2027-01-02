# Legiuner perang Marcomanni sekitar 175: zirah bilah Newstead, helm Niedermörmter, pedang bergagang cincin, scutum
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/roman/kit.py').read(),'roman/kit.py','exec'))
Z=Zirah('marcomanni'); K=Z.K
Z.bahan('besi','besi_tempa','besi_gelap','besi_terang','perunggu','perunggu_terang','linen','linen_cawat','kulit_sabuk','tali_kulit','kulit_sarung','sol','kayu_tombak','kayu_gagang','kayu','kayu_perisai','tali_pegangan','tepi_perisai','kulit','tepi_sepatu','kuningan','tulang_gagang','gelap',wol_tunik='wol_halus #7e2f28',wol_celana='wol_halus #6b4e36',wol_leher='wol_halus #d8caa8',kulit_bot='kulit #3f2a1c',sarung_merah='kulit #7a2c22',muka=dict(jenis='ubin',peta='shield.jpg',kasar=.55))
Z.sepatu_tali('sepatu','kulit_bot',tinggi=.095)
Z.brakae('celana','wol_celana',bawah=-1.20)
Z.tunika(hem=-1.075,lengan=.50,lengan_prof=[(0,.005),(.20,.008),(.38,.006),(.50,.003)])
Z.focale('leher','wol_leher')
Z.segmentata('zirah','besi_terang','kuningan','tali_kulit',n=7,jenis='newstead')
Z.cingulum('sabuk','kulit_sabuk','perunggu',y=-.632,w=.0200,n=14,tali=0)
b='perunggu_terang'; H=helm_galea(Z,b,'perunggu',jenis='italia',leher=.088,turun=.062,alis=False,bos=False,jambul_duduk=None,Yt=.168,pipi=PIPI_LEBAR,panjang=.126,dahi=False,tepi=b,miring=.50,rusuk=2)
H.pita_tegak(b,sudut=(0,180),w0=.0300,w1=.0300,f0=.10,f1=.985,teb=.0010,nm='rusuk',cembung=.0022); H.pita_tegak(b,sudut=(90,-90),w0=.0120,w1=.0120,f0=.14,f1=.985,teb=.0010,nm='rusuk',cembung=.0040)
q=H.tahap('rusuk',12,(0,.20,0))
for t0 in(0,180):
    f=np.linspace(.12,.97,31)
    for dx in(-.016,0,.016): R_=np.maximum(np.hypot(*H(W(t0),f)[:,[0,2]].T),.022); K.pipa(f'{q}__{b}',H(W(t0)+dx/R_,f,.0034),.0020,ns=6)
    for dx in(-.0285,.0285): ff=np.linspace(.12,.94,34); R_=np.maximum(np.hypot(*H(W(t0),ff)[:,[0,2]].T),.034); [K.bola(f'{q}__{b}',p,.0021,(1,1,1),1) for p in H(W(t0)+dx/R_,ff,.0014)]
H.puncak(b,profil=((0,.0200),(.002,.0215),(.005,.0205),(.008,.0120),(.011,.0165),(.014,.0160),(.017,.0070),(.021,.0100),(.027,.0095),(.030,.0008)))
q=H.tahap('dahi',20,(0,.02,.14)); Fv=lambda a,v,o=0.:(lambda a,v,o:(lambda t,g:H(t,.155+.055*v,.0030+g+o))(a*W(76),(.030*(1-np.abs(a)**3.)+.004)*ss((v+1.02)/.25)*ss((1.02-v)/.25)*1.))(*KET(a,v,o))
a=np.linspace(-1,1,69); K.lembar(f'{q}__{b}',Fv,a,np.linspace(-1,1,13),-.0010,.0010,H.luar); [[K.bola(f'{q}__{b}',p,.0022,(1,1,1),1) for p in Fv(np.linspace(-.97,.97,62),sv*.62,.0010)] for sv in(1,-1)]; rg=np.random.default_rng(4)
[K.pipa(f'{q}__perunggu',np.array([Fv(x,.28,.0012),Fv(x+.010*rg.integers(-1,2),-.28,.0012)]),.0009,ns=4) for x in np.linspace(-.70,.70,44)]; t=np.linspace(W(-58),W(58),60); [K.bola(f'{q}__{b}',p,.0020,(1,1,1),1) for p in H(t,.062+.030*np.cos(t*1.5)+.012*np.abs(np.sin(t*1.5)),.0012)]
H.telinga_pelat(b,t0=72,t1=112,lebar=.018,nm='tengkuk')
KP=Kaku(); LB=.54; g=sarung_pedang(KP,LB,[(0,.0270),(.6,.0235),(.93,.0190),(1,.0120)],kulit='sarung_merah',logam='perunggu_timah',gelang=(.10,),ujung=.050,nm='pedang',gelang_h=.006); gagang_sarung(KP,'pedang__kayu_gagang',GP=0.088); palang_pedang(KP,'pedang__besi_tempa',.008,L=.030,h=.0045,t=.0100); a=np.linspace(0,2*np.pi,33)[:-1]; KP.pipa('pedang__besi',np.stack([.027*np.cos(a),-.120+.027*np.sin(a),0*a],1),.0040,True,ns=9); Z.telamon(KP,g,w=.0200,sisi=1,off=.0050)
T=Kaku(); b_=hasta(T,L=2.10,mata=.22)
c=Cat(.84,1.02,'#8a2620')
for sy in(1,-1):
    for dx,an in((0,90),(-.085,118),(.085,62)): c.petir((dx,sy*.27),an*sy,.34,'#dcb04a',lebar=.030)
for sx in(1,-1):
    for at in(1,-1): c.sayap((sx*.085,at*.015),'#dcb04a',L=.27,arah=sx,atas=at,n=5,sela='#8a2620')
c.simpan(AS(Z)+'shield.jpg')
S=Kaku(); SP=scutum(.66,1.02,.22,'persegi'); qp=perisai_siap(S,SP,muka='muka',dalam='kayu_perisai',tepi='kuningan'); umbo(S,SP,'perunggu_terang',r=.060,h=.060,kotak=(.110,.090))
Z.selesai(['sepatu','celana','tunik','leher','zirah','sabuk','helm','pedang','tombak','perisai'],'pedang',kanan=dict(K=T,grup='tombak',nama='tombak',r=.0125,titik=(-.40,-.52,.215),lantai=b_),perisai=qp)
