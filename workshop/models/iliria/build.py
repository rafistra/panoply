# Prajurit Iliria sekitar 500 SM: helm perunggu Trebenishte V, tombak dan pedang lengkung Vranjevo Selo, perisai bundar kecil
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/eastern/kit.py').read(),'eastern/kit.py','exec'))
Z=Zirah('iliria'); K=Z.K
Z.bahan('perunggu','besi','besi_tempa','perak','emas','linen','kulit_sabuk','tali_kulit','kulit_sarung','kulit_sepatu','tepi_sepatu','sol','kayu_tombak','papan','tepi_perisai','tali_pegangan','gagang','bulu_kuda',wol_tunik='wol #8a3f2c',pita_tenun='pita #d9c79a',muka='kulit #7a4a2c',cat_perisai='polos #d8cba6')
Z.sepatu('sepatu','kulit_sepatu',tinggi=.035,tepi='tepi_sepatu')
Z.baju('tunik','wol_tunik',hem=-1.03,leher=-.132,lengan=.20,longgar=.004,lengan_prof=[(0,.005),(.20,.016)],kibar=.046,lipat=.024,tepi='pita_tenun',tepi_w=.012,tepi_di=('hem','lengan','leher'),ikat=-.590)
Z.sabuk('sabuk','kulit_sabuk',y=-.590,w=.0250,ujung=0); Z.cakram_sabuk('sabuk','perunggu',r=.041)
Z.rambut(janggut=False,nm='rambut')
H=Helm(Z,AX=.1000,AF=.1200,AB=.1230,Yb=.034,Yt=.168,pang=2.15,profil=[(0,1),(.20,.985),(.42,.905),(.62,.77),(.80,.56),(.92,.34),(1,.03)])
H.kubah('perunggu',gulung=0); q_=lambda t:np.degrees(np.minimum(t,2*np.pi-t))
H.dinding('perunggu',lambda t:np.interp(q_(t),[34,39,46,58,74,92,120,180],[.118,.152,.146,.112,.082,.070,.070,.076]),lambda t,v:np.interp(q_(t),[34,60,90,130,180],[-.012,-.010,-.006,.004,.006])*v+np.where(q_(t)>110,.018,0)*v**4,t0=34.,nu=121,nv=17,gulung=.0016)
H.rusuk_puncak('perunggu',.031,.0024); H.rusuk_puncak('perunggu',.0235,.0015,nm='rusuk_dalam'); H.pita_busur('emas',-33,33,.03,.20,nm='lembar',tepi='emas',mutiara='emas')
e=np.linspace(0,1,40)
for s_ in(0,np.pi): x=-30+60*e; H.K.pipa('kabuto_lembar__emas',H(W(x),.115+.030*np.sin(e*8*np.pi+s_),.0030),.0011,ns=5)
H.jambul_kuda('bulu_kuda',tinggi=.075,lebar=.016,f0=.10,ekor=.20,alas='kulit_sabuk',n=620,r=.0017)
palmet=[(0,-.022),(.006,-.010),(.019,-.014),(.014,.000),(.022,.010),(.010,.010),(.008,.024),(0,.017),(-.008,.024),(-.010,.010),(-.022,.010),(-.014,0),(-.019,-.014),(-.006,-.010)]; H.tempel('perak',palmet,t0=W(104),f0=-.16,nm='palmet',cermin_=True,o=.0030,geser=(0,0,-.10))
LB=.44; lb=[(0,.0120),(.35,.0125),(.65,.0185),(.85,.0165),(1,.0008)]
KP=Kaku(); g=sarung_pedang(KP,LB,lb,RC=-.52,logam='besi',gelang=(.05,.17),nm='pedang',gelang_h=.008,ujung=.03); gagang_pedang(KP,'pedang__gagang',GP=.050,w=.0125,lilit=0); palang_pedang(KP,'pedang__gagang',.012,L=.026,h=.0070,t=.0100); bonggol(KP,'pedang__gagang',-.046,'kacang',r=.017,t=.008); Z.gantung(KP,g,sisi=1)
T=Kaku(); tombak_lengkap(T,-1.10,1.02,.37,.0125,'tombak',bentuk=((0,.16,.26,.44,.80,1),(.0090,.0095,.0200,.0270,.0150,.0006)),besi='besi')
S=Kaku(); R_=.30; dl,bl=perisai_lingkar(S,R_,.030,TK=.008,umbo='besi',umbo_r=.050,umbo_h=.040); e=np.linspace(0,2*np.pi,61)[:-1]; zf=lambda r:-.030*(r/R_)**2+.0012
for r in(.095,.255): S.pipa('perisai__cat_perisai',np.stack([r*np.sin(e),r*np.cos(e),0*e+zf(r)],1),.0026,True,ns=5)
for i in range(6):
    a=i*np.pi/3; c=np.array([np.sin(a),np.cos(a)])*.175
    for r in(.018,.046,.030): p=c+np.stack([np.sin(e[::2]),np.cos(e[::2])],1)*r; S.pipa('perisai__cat_perisai',np.c_[p,zf(np.linalg.norm(p,axis=1))],.0020,True,ns=5)
Z.ikut=dict(rambut='helm')
Z.selesai(['sepatu','tunik','sabuk','helm','pedang','tombak','perisai'],'helm',kanan=dict(K=T,grup='tombak',nama='tombak',r=.0125,titik=(-.40,-.52,.215),lantai=-1.112),perisai=dict(K=S,dalam=dl,belakang=bl,HZ=[0,0,-.046],r=.0098))
