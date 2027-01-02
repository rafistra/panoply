# Signifer Pintaius menurut batu nisannya di Bonn: kulit beruang di atas helm, jaket di atas baju rantai, panji kohort
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/roman/kit.py').read(),'roman/kit.py','exec'))
Z=Zirah('pintaius'); K=Z.K
Z.bahan('besi','besi_tempa','besi_gelap','besi_terang','perunggu','perunggu_terang','linen','linen_cawat','kulit_sabuk','tali_kulit','kulit_sarung','sol','kayu_tombak','kayu_gagang','kayu','kayu_perisai','tali_pegangan','tepi_perisai','kulit','tepi_sepatu','kuningan','tulang_gagang','gelap','perak','rantai','emas_sepuh','bulu_beruang',wol_tunik='wol_halus #9a4634',kulit_bot='kulit #5a3a24',kulit_jaket='kulit #a07a50',wol_merah='wol_halus #a3352a')
Z.cawat('cawat','linen_cawat',sabuk=None,turun=-.80)
Z.bot_jari('bot','kulit_bot',tinggi=.060) if False else Z.sepatu('bot','kulit_bot',tinggi=.050,tepi='tepi_sepatu')
for sg in(1,-1): T_,L_=Z.tungkai(-1.500,-1.600,.0012); [K.pipa('bot__tali_kulit',T_(np.linspace(-.40,.40,9),x+.014*np.linspace(-.4,.4,9)*(1 if i%2 else -1))*[sg,1,1],.0017,ns=5) for i,x in enumerate((.012,.030,.048))]
Z.tunika(hem=-1.085,lengan=.16,hem_prof=lambda a:-.035*np.clip(np.cos(a),0,1)**2)
Z.hamata('rantai',hem=-.860,lengan=.150)
Z.baju('jaket','kulit_jaket',hem=-.820,lengan=.118,leher=-.140,tebal=.0066,jarak=.0020,longgar=.003,lengan_prof=[(0,.005),(.118,.008)],kibar=.018,lipat=0.,kerut=.0,ikat=-.600)
Z.angkat_tali=.0085; Z.cingulum('sabuk','kulit_sabuk','kuningan',y=-.612,w=.0210,n=16,tali=4,panjang=.20,bandul='daun')
T2=TabungBadan(np.minimum(Z.B,.2),Z.lo,Z.h,Z.CZ,-.80,-.50,.0,None,None); G2=lambda a,v,o=0.:(lambda a,v,o:(lambda Y:np.stack([(T2.r(a,Y)+.0042+o)*np.sin(a),Y,T2.CZ+(T2.r(a,Y)+.0042+o)*np.cos(a)],-1))(-.655-.022*np.sin(a)+v))(*KET(a,v,o)); K.lembar('sabuk__kulit_sabuk',G2,np.linspace(-np.pi,np.pi,121),np.linspace(-.0190,.0190,5),-.0018,.0018,Z.luar)
for a in np.linspace(-np.pi,np.pi,19)[:-1]: K.lembar('sabuk__kuningan',lambda u,v,a=a:G2(a+u,v,.0006),np.linspace(-.118,.118,7),np.linspace(-.0165,.0165,4),0.,.0012,Z.luar)
KD=Kaku(); pugio(KD,rangka=True); Z.pasang_pugio(KD,t=-58)
KP=Kaku(); g=gladius(KP,'mainz',sarung='kulit_sarung',logam='kuningan'); Z.gantung(KP,g,sisi=1,pit=(58,66),yaw=(-6,4),zz=(-.01,.03,.06),tali='kulit_sabuk')
H=helm_coolus(Z,'perunggu_terang',leher=.040); Z.gabung_tahap(puncak='kubah')
kulit_hewan(Z,H,'beruang',nm='kulit',bahan='bulu_beruang',lepas=True,panjang=-.600,bahu=.175)
T=Kaku(); b=tiang(T,'panji',bawah=-1.10,atas=.80,r=.0145,palang=0); pr='panji__perunggu_terang'; T.pipa('panji__besi',np.array([[0,-.95,0],[.050,-.945,0],[.085,-.92,0],[.092,-.89,0]]),np.array([.0075,.0075,.0055,.001]),ns=8)
_keping_ms(T,'panji__besi',np.array([(0,.945),(-.018,.868),(-.010,.815),(-.006,.800),(.006,.800),(.010,.815),(.018,.868)]),-.0035,.0035,lambda Q:Q,.0028); karangan_tiang(T,'panji',.735,.055,daun='emas_sepuh',n=13,pj=.030); _bentang(T,'panji',.655,.082,r=.0070,ujung='perunggu_terang')
for sg in(1,-1): T.pipa('panji__tali_kulit',np.array([[sg*.072,.650,.004],[sg*.074,.610,.004]]),.0022,ns=5); T.bola(pr,[sg*.074,.592,.004],.0095,(1,1.6,1),2); T.bola('panji__kuningan',[sg*.074,.606,.004],.0102,(1,.6,1),1)
_cakram_tiang(T,pr,.555,.075,nm2='panji__perak'); 
E2=Kaku(); elang(E2,'panji',y=.345,sk=.74,bahan='emas_sepuh',petir='perunggu_terang',karangan=False); [T.tambah(n_,(np.asarray(m[0])+[0,0,.030],)+tuple(m[1:])) for n_,m in E2.hasil().items()]; T.pipa(pr,np.array([[0,.335,0],[0,.337,.040]]),.0085,ns=9)
for y,r in((.235,.024),(.225,.018)): bubut(T,'panji__kuningan',y+np.array([-.010,-.008,.008,.010]),[.0145,r,r,.0145],20)
bulan_panji(T,'panji',-.145,r=.075); [T.bola(pr,[0,y,0],1.,(.045,.036,.045),3) for y in(-.245,-.330)]
bubut(T,'panji__kayu',[-.470,-.468,-.400,-.398],[.018,.040,.040,.018],28); rg=np.random.default_rng(5); [T.pipa('panji__wol_merah',np.array([[r_*np.sin(a),-.405,r_*np.cos(a)],[r_*1.45*np.sin(a),-.455,r_*1.45*np.cos(a)],[r_*(1.9+rg.uniform(-.15,.15))*np.sin(a),-.520-rg.uniform(0,.020),r_*1.9*np.cos(a)]]),np.array([.0048,.0052,.0026]),ns=5) for r_ in(.042,.046) for a in np.linspace(0,2*np.pi,37)[:-1]]
Z.selesai(['cawat','bot','tunik','rantai','jaket','sabuk','pedang','belati','helm','kulit','panji'],'kulit',kanan=dict(K=T,grup='panji',nama='panji',r=.0145,titik=(-.40,-.52,.215),lantai=b,mata=(1.,0,0)))
