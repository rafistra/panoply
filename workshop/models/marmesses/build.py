# Prajurit Prancis timur sekitar abad ke-9 SM: zirah dada perunggu Marmesses berbintik, helm bersirip gaya Bernieres-d'Ailly, pedang dan tombak perunggu
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/greek/kit.py').read(),'greek/kit.py','exec'))
exec(compile(open('/home/claude/zirah/bengkel/europe/bronze.py').read(),'europe/bronze.py','exec'))
Z=Zirah('marmesses'); K=Z.K
Z.bahan('perunggu','perunggu_terang','linen','kulit_sabuk','tali_kulit','kulit_sarung','kulit_sepatu','tepi_sepatu','sol','kayu_tombak','rambut_kepala',wol_tunik='wol #7d4a2e',pita_tenun='pita #c9a766',perunggu_hias='logam_kilap #cfa25c')
Z.sepatu('sepatu','kulit_sepatu',tinggi=.030,tepi='tepi_sepatu')
Z.baju('tunik','wol_tunik',hem=-1.03,leher=-.142,lengan=.20,longgar=.003,lengan_prof=[(0,.004),(.20,.012)],kibar=.044,lipat=.022,tepi='pita_tenun',tepi_w=.011,tepi_di=('hem','lengan'),ikat=-.60)
Z.sabuk('sabuk','kulit_sabuk',y=-.622,w=.0160,ujung=0); Z.cakram_sabuk('sabuk','perunggu_terang',r=.024,bonggol_=.007,cincin_=1)
# pelindung betis perunggu berbintik, diikat tali di belakang
def hb(K2,F,T):
    lu=lambda p:u_(T.luar(p))
    for c in(.30,-.34):
        for r,n in((.34,20),(.17,11)): a=np.arange(n)*2*np.pi/n; p=F(r*1.15*np.cos(a),c+r*.62*np.sin(a)); paku(K2,'betis__perunggu_hias',p+lu(p)*.0014,lu(p),.0034,.0026)
        p=F(np.array([0.]),np.array([c])); paku(K2,'betis__perunggu_hias',p+lu(p)*.0014,lu(p),.0070,.0045)
    b=np.linspace(-.90,.90,34)
    for s in(1,-1): p=F(0*b+s*.84,b); paku(K2,'betis__perunggu_hias',p+lu(p)*.0014,lu(p),.0036,.0028); K2.pipa('betis__perunggu_hias',F(0*b+s*.74,b)+lu(F(0*b+s*.74,b))*.0014,.0012,ns=5)
Z.pelindung_kaki('betis','perunggu_terang',y0=-1.118,y1=-1.505,sudut=100,lebih=.0065,teb=.0014,tepi=.0022,tali='tali_kulit',lutut=0.,n_tali=3,hias=hb)
# zirah: dua lembar perunggu yang bertemu di puncak bahu, kerah tegak, lubang lengan lebar
A_=Cangkang.ATAS; nm='zirah__perunggu_hias'; dd=lambda x,s:.0065*(np.exp(-((np.abs(x)-.066)/.044)**2-((s+.045)/.050)**2)); dp=lambda x,s:.0060*np.exp(-((np.abs(x)-.070)/.050)**2-((s-.01)/.075)**2)-.006*g_(x,.016)*ss((s+.22)/.06)
h6=lambda g:halus_garis(g,6); bw=-.285
gd=h6([(0,bw),(.176,bw),(.176,bw),(.176,-.118),(.176,-.118),(.160,-.080),(.137,-.015),(.130,.070),(.132,.160),(.140,A_),(.140,A_)]); gb=h6([(0,bw),(.166,bw),(.166,bw),(.166,-.118),(.166,-.118),(.146,-.085),(.118,-.020),(.108,.060),(.118,.160),(.140,A_),(.140,A_)])
Fd,Fb=zirah_cangkang(Z,'zirah','perunggu_terang',gd,gb,leher=(.084,-.186,-.140),relief=dd,relief_b=dp,kembang=.016,y_bawah=-.585,kerah=.020,h=.0062,medan=False); Cd,Cb=Fd,Fb; Fd,Fb=luar_teb(Fd),luar_teb(Fb)
D=lambda F,g,j=.0108,r=.0042,h=.0032,**k:deret(K,nm,F,g,j,r,h,**k); G=lambda F,g,r=.0015,**k:garis_timbul(K,nm,F,g,r,**k)
# depan: dua lengkung leher, lengkung lubang lengan, dada, iga, gugus bintik, bingkai bawah dan sisi
def lk(s0,xa,n=9,A=A_-.004): a=np.linspace(0,1,n); return np.c_[xa*a**.75,s0+(A-s0)*a**2.1]
for s0,xa in((.082,.098),(.056,.110)): G(Fd,lk(s0,xa))
D(Fd,lk(.069,.104))
pj=lambda d:[(.104-d*.3,.050-d*.3),(.055,.034-d),(0,.030-d)]
G(Fd,pj(0)); D(Fd,pj(.012)); G(Fd,pj(.024))
for d in(.012,.036): G(Fd,[(.130-d,.205),(.120-d,.070),(.128-d,-.010),(.146-d,-.070),(.162-d,-.105)])
D(Fd,[(.106,.205),(.096,.070),(.104,-.010),(.122,-.070),(.138,-.105)]); D(Fd,[(.084,.030),(.086,-.010),(.096,-.060),(.110,-.100)])
c=(.056,-.040); D(Fd,lingkar(c,.017,13)[:-1],.0092,.0040,.0034,tutup=True,halus_=False); G(Fd,lingkar(c,.026)[:-1],tutup=True,halus_=False); [paku(K,nm,Fd(np.array([s*c[0]]),np.array([c[1]])),normal_F(Fd,np.array([s*c[0]]),np.array([c[1]])),.0075,.0050) for s in(1,-1)]
ig=lambda d:[(.150,-.118-d),(.120,-.110-d),(.072,-.112-d),(.030,-.094-d),(0,-.068-d)]
G(Fd,ig(0)); D(Fd,ig(.011)); G(Fd,ig(.022))
for i,m in enumerate((4,5,6)): x=(np.arange(m)-(m-1)/2)*.0115; y=0*x-.122-i*.0115; paku(K,nm,Fd(x,y),normal_F(Fd,x,y),.0042,.0032)
for s in(-.262,-.226): G(Fd,[(.158,s),(0,s)],halus_=False)
D(Fd,[(.158,-.254),(0,-.254)],.0125,.0052,.0038,halus_=False); D(Fd,[(.134,-.236),(0,-.236)],halus_=False)
for x in(.136,.158): G(Fd,[(x,-.150),(x,-.226 if x<.15 else -.262)],halus_=False)
D(Fd,[(.147,-.150),(.147,-.242)],.0125,.0052,.0038,halus_=False)
xs=.170+0*np.arange(5); y=np.linspace(-.128,-.262,5); [paku(K,nm,Fd(s*xs,y),normal_F(Fd,s*xs,y),.0048,.0034) for s in(1,-1)]
# belakang: tulang punggung, rusuk miring, dua lengkung lubang lengan, bingkai
K.pipa(nm,Fb(np.zeros(40),np.linspace(.150,-.185,40),.0004),.0022,ns=6)
for d in(.010,.034): G(Fb,[(.108-d*.6,.205),(.108-d,.060),(.118-d,-.020),(.144-d,-.085)])
D(Fb,[(.094,.205),(.086,.060),(.096,-.020),(.122,-.085)]); G(Fb,lk(.150,.096)); D(Fb,lk(.138,.102)); G(Fb,lk(.126,.108))
for i in range(6): s0=.108-i*.040; G(Fb,[(.006,s0),(.045,s0-.012),(.078+.006*max(i-1,0),s0-.036)])
D(Fb,[(.008,-.072),(.045,-.084),(.112,-.118)]); G(Fb,[(.008,-.084),(.045,-.096),(.116,-.130)]); D(Fb,[(.012,-.105),(.012,-.180)],halus_=False)
for s in(-.262,-.214): G(Fb,[(.150,s),(0,s)],halus_=False)
D(Fb,[(.150,-.252),(0,-.252)],.0125,.0052,.0038,halus_=False); D(Fb,[(.126,-.228),(0,-.228)],halus_=False)
for x in(.128,.152): G(Fb,[(x,-.135),(x,-.214 if x<.14 else -.262)],halus_=False)
D(Fb,[(.140,-.135),(.140,-.240)],.0125,.0052,.0038,halus_=False)
Z.tambah_medan(('zirah__',))
Z.rambut(janggut=False,nm='rambut')
H=Helm(Z,AX=.1000,AF=.1240,AB=.1260,Yb=.030,Yt=.240,pang=2.05,profil=[(0,1),(.14,.995),(.30,.945),(.48,.825),(.66,.640),(.82,.415),(.94,.170),(1,.03)])
H.kubah('perunggu_terang',gulung=.0028); q=H.tahap('kubah',50,[0,.13,0])+'__perunggu_terang'; a=np.linspace(-np.pi,np.pi,97)[:-1]; K.pipa(q,H(a,0*a+.045,.0014),.0016,True,ns=6)
e=np.linspace(0,1,81); sirip_helm(H,'perunggu_terang',lambda e:np.interp(e,[0,.04,.30,.50,.70,.96,1],[.014,.020,.034,.040,.034,.020,.014]),f0=.27)
q=H.tahap('paku',18,[0,.02,.12])+'__perunggu_terang'
for t_ in(0.,np.pi):
    for f_ in(.075,.140,.205): p=H(t_,f_,.0012); n_=H.n(t_,f_); K.pipa(q,np.array([p-n_*.002,p+n_*.004,p+n_*.024,p+n_*.030]),np.array([.0088,.0082,.0022,.0004]),ns=12)
for s in(1,-1): p=H(s*np.pi/2,.33,.0010); n_=H.n(s*np.pi/2,.33); K.pipa(q,np.array([p-n_*.002,p+n_*.005]),np.array([.0100,.0090]),ns=14); K.bola(q,p+n_*.013,.0155,(1,1,1),3)
T=Kaku(); tombak_lengkap(T,-1.10,1.02,.22,.0125,'tombak',bentuk=((0,.16,.30,.48,.80,1),(.0100,.0105,.0190,.0220,.0120,.0006)),besi='perunggu_terang')
LB=.52; lb=[(0,.0190),(.10,.0165),(.45,.0190),(.68,.0200),(.80,.0110),(1,.0010)]
KP=Kaku(); g=sarung_pedang(KP,LB,lb,logam='perunggu',gelang=(.05,.17),nm='pedang',gelang_h=.008,ujung=.045); gagang_perunggu(KP,'pedang','perunggu_terang',jenis='volut'); Z.gantung(KP,g,sisi=1)
Z.ikut=dict(rambut='helm')
Z.selesai(['sepatu','tunik','sabuk','betis','zirah','helm','pedang','tombak'],'helm',kanan=dict(K=T,grup='tombak',nama='tombak',r=.0125,titik=(-.40,-.52,.215),lantai=-1.112))
