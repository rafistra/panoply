# Thureophoros sekitar 180 SM menurut nisan lukis Salmamodes dari Sidon: baju rantai, helm berbusur dahi dan bervolut, perisai lonjong berusuk
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/greek/kit.py').read(),'greek/kit.py','exec'))
Z=Zirah('thureophoros'); K=Z.K
Z.bahan('perunggu','perunggu_terang','besi','besi_tempa','linen','kulit_sabuk','tali_kulit','tepi_sepatu','sol','kayu_tombak','papan','tali_pegangan','gading','rambut_kepala',kulit_bot='kulit #5b3a24',tali_merah='polos #7c3a2a',wol_tunik='wol_halus #8f4029',rantai='rantai #868d98',tali_pedang='polos #7f3a2c',tepi_tali='polos #c9c3b6',kulit_sarung='kulit #b0736a',bulu_jambul='polos #7b3524',muka='polos #cfc6ae',tepi_perisai='polos #7c8794',rusuk_kayu='polos #b98d42')
Z.sepatu('bot','kulit_bot',tinggi=.100,tepi='tepi_sepatu')
Z.baju('tunik','wol_tunik',hem=-1.060,leher=-.128,lengan=.17,longgar=.004,lengan_prof=[(0,.005),(.17,.016)],kibar=.050,lipat=.026)
Z.baju('rantai','rantai',hem=-.884,leher=-.140,lengan=.045,tebal=.0050,jarak=.0012,longgar=.003,lengan_prof=[(0,.003),(.05,.004)],kibar=.034,lipat=.012,nl=7,ikat=-.60,cekik=.004,n=24000)
for sg in(1,-1):      # tali sepatu di depan
    T_,L_=Z.tungkai(-1.475,-1.560,.0012)
    for i in range(5): x=.006+i*.016; a=np.linspace(-.42,.42,9); q=T_(a,x+.008*a*(1 if i%2 else -1)*2); K.pipa('bot__tali_merah',q*[sg,1,1],.0017,ns=5)
Z.rambut(janggut=False,nm='rambut',garis=((0,.064),(.55,.060),(.95,.038),(1.25,-.018),(1.50,.005),(1.75,-.045),(2.10,-.105),(3.15,-.118)),tebal=.0070)
H=Helm(Z,AX=.1010,AF=.1230,AB=.1270,Yb=.040,Yt=.172,pang=2.1,profil=[(0,1),(.20,.985),(.42,.905),(.62,.77),(.80,.56),(.92,.34),(1,.03)],relief=lambda t,f:.0070*g_(f-.34*np.clip(1-q_(t)/78,0,1),.045)*np.clip((84-q_(t))/10,0,1))
H.kubah('perunggu_terang',gulung=0)
lb_=halus_sudut([0,40,75,100,130,180],[.030,.026,.008,.010,.030,.040]); H.pinggiran('perunggu_terang',lebar=lb_,turun=lambda t,v:np.interp(q_(t),[0,60,110,180],[.30,.30,.9,.95])*v,nu=121,f0=.0)
e=np.linspace(0,1,40)      # volut di atas telinga
H.K.pipa('x__x',np.zeros((2,3))+[[0,0,0],[0,0,.001]],.0001) if False else None
q=H.tahap('hias',15,[0,.02,.14])
for sg in(1,-1):
    an=e*4.2*np.pi; rr=.0165*(1-e*.86); a0=W(84); p=H(a0+(-rr*np.cos(an))/.10,.13+(rr*np.sin(an))/H.LP,.0032); K.pipa(f'{q}__perunggu_terang',p*[sg,1,1],np.interp(e,[0,1],[.0026,.0016]),ns=6)
H.puncak('perunggu_terang',profil=((0,.012),(.006,.010),(.012,.006),(.020,.0065),(.024,.002)))
H.rumbai('bulu_jambul',n=150,panjang=.20,r=.0021,buka=.35,jatuh=.80,arah=180,nm='jambul')
for sg in(1,-1):
    for i in range(7): s0=H(W(sg*(96+i*1.6)),.10,.004); K.pipa(H.tahap('jambul',5,[0,.26,0])+'__bulu_jambul',s0+np.outer(e[::6],[sg*.012,-.155-.006*i,-.030])+np.c_[sg*.018*np.sin(e[::6]*np.pi),0*e[::6],0*e[::6]],.0021*np.linspace(1.1,.5,len(e[::6])),ns=4)
LB=.55; lb=[(0,.0250),(.5,.0185),(.9,.0120),(1,.0070)]
KP=Kaku(); g=sarung_pedang(KP,LB,lb,logam='perunggu_terang',gelang=(.05,.18),nm='pedang',gelang_h=.008,ujung=.035); gagang_pedang(KP,'pedang__gading',GP=.046,lilit=0); palang_pedang(KP,'pedang__perunggu_terang',.010,L=.030,h=.0060,t=.0095); bonggol(KP,'pedang__perunggu_terang',-.046,'bola',r=.014); Z.telamon(KP,g,bahan='tali_pedang',w=.0140)
T=Kaku(); tombak_lengkap(T,-1.10,.98,.22,.0118,'tombak',bentuk=((0,.16,.28,.46,.80,1),(.0085,.0090,.0160,.0190,.0110,.0006)),besi='besi')
S=Kaku(); SP=lonjong(.50,.95,bulge=.045,tegak=.015); dl,bl,HZ=perisai_bentuk(S,SP,rt=.0060)
rusuk_perisai(S,'perisai__rusuk_kayu',SP,lambda v:.009+.030*np.exp(-(v/.20)**2),lambda v:.010+.034*np.exp(-(v/.20)**2))
bp=[(-.090,.030),(-.078,0),(-.090,-.030),(-.045,-.024),(-.025,-.040),(.025,-.040),(.045,-.024),(.090,-.030),(.078,0),(.090,.030),(.045,.024),(.025,.040),(-.025,.040),(-.045,.024)]
def Fb(x,y,o=0.): x,y,o=np.broadcast_arrays(np.asarray(x,float),np.asarray(y,float),np.asarray(o,float)); v=y/.475; h=(.010+.034*np.exp(-(v/.20)**2)); w=.009+.030*np.exp(-(v/.20)**2); z=SP(x/.25,v)[...,2]+np.maximum(h*np.sqrt(np.clip(1-(x/w)**2,0,1)),.0012); return np.stack([x,y,z+.0010+o],-1)
lembar_garis(S,'perisai__besi_tempa',Fb,bp,.0012,lambda Q:0*Q+[0,0,1.],h=.004)
for x in(-.070,.070): paku(S,'perisai__besi_tempa',Fb(np.array([x]),np.array([0.]),.0012),[[0,0,1.]],.0045,.0028)
Z.ikut=dict(rambut='helm')
Z.selesai(['tunik','bot','rantai','helm','pedang','tombak','perisai'],'helm',kanan=dict(K=T,grup='tombak',nama='tombak',r=.0118,titik=(-.40,-.52,.215),lantai=-1.112),perisai=dict(K=S,dalam=dl,belakang=bl,HZ=HZ,r=.0098,bawah=-.475))
