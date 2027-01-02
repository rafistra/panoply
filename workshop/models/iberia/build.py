# Prajurit Iberia menurut relief Osuna: tunik pendek putih bertepi merah ungu, tudung urat, falcata, lembing besi, perisai lonjong
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/roman/kit.py').read(),'roman/kit.py','exec'))
Z=Zirah('iberia'); K=Z.K
Z.bahan('besi','besi_tempa','perunggu','perunggu_terang','linen','kulit_sabuk','tali_kulit','kulit_sarung','kayu','tali_pegangan','tepi_perisai','tulang_gagang',wol_tunik='linen #e9e2d0',tepi_ungu='pita #7d2444',urat='polos #b98d54',urat_tua='polos #94683a',papan='kayu #9a764c',muka=dict(jenis='ubin',peta='shield.jpg',kasar=.6),rusuk_kayu='kayu #8a6a42',umbo_besi='besi_tempa #7c8086')
Z.tunika(hem=-.975,lengan=.075,lengan_prof=[(0,.004),(.075,.012)],ikat=-.600,tepi='tepi_ungu',tepi_w=.024,tepi_di=('hem','lengan','leher'),kibar=.036,lipat=.022)
Z.sabuk('sabuk','kulit_sabuk',y=-.605,w=.0250,ujung=0); ke=di_atas(lambda a,b:Z.Sb(a,b/.025),0.,0.,.0034,Z.luar); _keping_ms(K,'sabuk__perunggu_terang',bulatkan(.070,.052,.003,3),0.,.0022,ke,.0006); [K.pipa('sabuk__perunggu',ke(np.vstack([bulatkan(.070*q,.052*q,.002,2),bulatkan(.070*q,.052*q,.002,2)[:1]])@np.eye(2,3)+[0,0,.0024]),.0007,ns=4) for q in(.86,.72)]; paku(K,'sabuk__perunggu',ke(np.array([[x,y,.0022] for x in(-.026,.026) for y in(-.017,.017)])),Z.luar(ke(np.zeros((1,3)))),.0026,.0018)
H=Helm(Z,AX=.0950,AF=.1120,AB=.1150,Yb=.034,Yt=.140,pang=2.1,profil=PROFIL_BULAT,rim=lambda t:-.030*ss((q_(t)-70)/35)); H.kubah('urat_tua',gulung=.0024,teb=.0020)
n=17; a=np.linspace(-np.pi,np.pi,121)[:-1]
for i in range(n): f=.03+.95*(i+.5)/n; K.pipa('kabuto_kubah__urat',H(a,0*a+f,.0024),.0036*(1+.14*np.sin(a*34+i*2.1)),True,ns=6)
K.bola('kabuto_kubah__urat',H.pusat(.003),.0085,(1,.5,1),2)
H.pita_datar('kulit_sabuk',f0=.0,f1=.150,teb=.0070,nm='dahi',o=.0008)
q=H.tahap('tengkuk',30,(0,-.04,-.10)); U=np.minimum(np.minimum(Z.B,Z.L),.2); m=18
for i in range(m):      # tali urat yang jatuh menutup tengkuk
    t=W(78+(282-78)*i/(m-1)); p0=H(t,.02,.0075); ys=np.linspace(p0[1],-.195-.008*np.sin(i*1.7),16); dr=np.array([np.sin(t),0,np.cos(t)]); tt=t+.10*np.sin(i*2.3)*np.linspace(0,1,16); d=np.stack([np.sin(tt),0*tt,np.cos(tt)],1); r=radius(U,Z.lo,Z.h,np.stack([0*ys,ys,0*ys-.008],1),d,.24)+.0075; r=np.maximum(r,np.interp(ys,[-.10,p0[1]],[.0,np.hypot(p0[0],p0[2]+.008)])); r=N.gaussian_filter1d(np.maximum.accumulate(r),1.3,mode='nearest'); c=np.stack([d[:,0]*r,ys,-.008+d[:,2]*r],1); K.pipa(f'{q}__{"urat" if i%2 else "urat_tua"}',c,.0078*np.interp(np.linspace(0,1,16),[0,.9,1],[1,1,.6])*(1+.10*np.sin(np.arange(16)*2.4+i)),ns=7)
KP=Kaku(); LB=.47; fb=[(0,.0165),(.20,.0160),(.45,.0205),(.70,.0265),(.88,.0190),(1,.0040)]; g=sarung_pedang(KP,LB,fb,RC=-.85,kulit='kulit_sarung',logam='besi_tempa',gelang=(.06,.18),ujung=.050,mulut=.040,nm='pedang2',gelang_h=.007); Z.telamon(KP,g,w=.0100)
T=Kaku(); lb_=kopis(T,'pedang',LB=.48,besi='besi_tempa',gagang='tulang_gagang')
c_,nx=_jalur(.020,-.75)(np.linspace(.03,.40,30)); [T.pipa('pedang__besi',c_-nx*(np.interp(np.linspace(.03,.40,30)/.48,*zip(*lb_))*q)[:,None]+[0,0,z*.0026],.0009,ns=4) for q in(.30,.48,.66) for z in(1,-1)]; palang_pedang(T,'pedang__besi_tempa',.016,L=.0200,h=.0050,t=.0100)
T.pipa('pedang__besi',np.array([[.046,-.072,0],[.052,-.040,0],[.046,-.008,0],[.018,.016,0]]),.0016,ns=5)
def muka_():
    c=Cat(.52,1.15,'#99482f'); b=lambda v:np.clip(1-np.abs(v)**2.3,0,1)**(1/2.3); c.bingkai(.045,.012,'#e4d7b6',b); c.bingkai(.075,.006,'#e4d7b6',b); c.simpan(AS(Z)+'shield.jpg')
muka_()
S=Kaku(); SP=scutum(.52,1.15,.025,'lonjong',p=2.3); qp=perisai_siap(S,SP,muka='muka',dalam='papan'); spina(S,SP,'rusuk_kayu',pelat='umbo_besi',pw=.120,ph=.045,w1=.040,h1=.046,w0=.014); z=zmuka(SP)
q=Kaku(); y=np.linspace(-.95,.89,40); bubut(q,'lembing__besi',np.r_[-.951,y,.90],np.r_[.0006,np.interp(y,[-.95,-.90,-.06,0,.06,.86,.89],[.002,.0045,.0052,.0075,.0052,.0045,.0040]),.0035],8); _keping_ms(q,'lembing__besi',np.array([(0,.955),(-.011,.893),(-.0045,.899),(-.0030,.870),(.0030,.870),(.0045,.899),(.011,.893)]),-.0020,.0020,lambda Q:Q,.0010)
R=sumbu([0,0,1.],4.); [S.tambah(n_,putar(mm,R,np.array([.055,.06,float(z(0.,0.))-.060]))) for n_,mm in q.hasil().items()]
Z.selesai(['tunik','sabuk','helm','pedang','lembing','perisai'],'helm',kanan=dict(K=T,grup='pedang',nama='pedang',r=.0135,titik=(-.36,-.62,.22),poros=(-.1,.75,.65)),perisai=qp) if False else Z.selesai(['tunik','sabuk','helm','pedang','lembing','perisai'],'helm',kanan=dict(K=T,grup='pedang',nama='pedang',r=.0135,titik=(-.36,-.60,.22)),perisai=qp)
