# Pengumban menurut Tiang Trajanus: tunik, jubah berisi batu, umban, pedang pendek, perisai lonjong, kaki telanjang
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/roman/kit.py').read(),'roman/kit.py','exec'))
Z=Zirah('pengumbantrajan'); K=Z.K
Z.bahan('besi','besi_tempa','besi_gelap','besi_terang','perunggu','perunggu_terang','linen','linen_cawat','kulit_sabuk','tali_kulit','kulit_sarung','sol','kayu_tombak','kayu_gagang','kayu','kayu_perisai','tali_pegangan','tepi_perisai','kulit','tepi_sepatu','kuningan','tulang_gagang','gelap','rambut_kepala',wol_tunik='wol_halus #d6c8a4',wol_jubah='wol #8a5f3c',batu='polos #8f8a7e',tali_umban='kulit #a98a5a',muka='kulit #8e3a2c')
Z.tunika(hem=-1.000,lengan=.20,ikat=-.600,longgar=.012) if False else Z.tunika(hem=-1.000,lengan=.20,ikat=-.600)
Z.sabuk('sabuk','kulit_sabuk',y=-.600,w=.0120,logam=None,ujung=.10)
KP=Kaku(); g=gladius(KP,'pompeii',sarung='kulit_sarung',logam='perunggu',LB=.45); Z.gantung(KP,g,sisi=-1,pit=(62,70),yaw=(-10,-2),zz=(-.01,.03,.06),tali='kulit_sabuk')
mantel(Z,y1=-1.06,geser=-74,lebar=56,bros=None,ruang=.018,lipat=.020)
F=Z.muka_badan(1); U_=np.minimum(Z.B,.2)      # kantong kain berisi batu di dada kiri
def kt(u,v,o=0.): u,v,o=KET(u,v,o); x=-.100+.245*(u+1)/2; y=-.285-.060*np.sin(np.pi*(u+1)/2*.9+.25)-.110*v*np.sin(np.pi*np.clip((u+1)/2*.94+.03,0,1))**.7+.030*(u+1)/2; dl=.066*np.sin(np.pi*np.clip((u+1)/2*.92+.04,0,1))**.8*np.sin(np.pi*np.clip(1-v,0,1)*.5)**.8; p=F(x,y,.004); return p+np.stack([0*x,0*x,dl+.0045*np.sin(v*17+u*3)*np.sin(np.pi*np.clip(v,0,1))+o],-1)
K.lembar('jubah__wol_jubah',kt,np.linspace(-1,1,61),np.linspace(0,1,33),-.0022,.0022,lambda Q:0*Q+[0,0,1.]); e=np.linspace(-1,1,61); K.pipa('jubah__wol_jubah',kt(e,0*e,0.),.0062,ns=9); rg=np.random.default_rng(3)
for i,(u,h,d) in enumerate(((-.42,.004,.026),(-.18,.000,.030),(.06,-.002,.032),(.30,-.001,.032),(.52,.004,.026),(-.30,.022,.022),(-.05,.022,.024),(.18,.022,.026),(.40,.022,.022))): p=kt(u,.0); q=F(np.array([p[0]]),np.array([p[1]]),.004)[0]; c=np.array([p[0],p[1]-.008+h,q[2]+max(.018,(p[2]-q[2])*.48)]); K.bola('jubah__batu',c,.0225+.0035*rg.uniform(-1,1),(1+.12*rg.uniform(-1,1),.92,1),3)
e=np.linspace(0,1,40); Z._lidah_bahu('jubah','wol_jubah',x=.100,lebar=.042,y0=-.300,a0=10,a1=150,teb=.0040,kaku=.0,naik=.018); [Z.potong(('jubah2__',),None) for _ in()]
Z.rambut_keriting(nm='rambut',tebal=.0080); Z.rambut(janggut=True,nm='janggut',tebal=.0060)
T=Kaku(); k=.0; L=.62
for s_ in(1,-1): e=np.linspace(0,1,20); T.pipa('umban__tali_umban',np.stack([s_*(.004+.016*e**2),.060-(.060+L)*e,.006*np.sin(e*3)*s_+0*e],1),.0027,ns=6)
T.pipa('umban__tali_umban',np.array([[.004,.060,0],[.012,.085,.004],[.0,.100,.006],[-.010,.084,.004],[-.002,.062,0]]),.0024,ns=6); yk=-L-.004
def kb(a,b,o=0.): a,b,o=KET(a,b,o); th=a*W(118); r=.0285+o; w=.030*np.sqrt(np.clip(1-(a*.86)**2,0,1)); return np.stack([r*np.sin(th),yk-.012-r*np.cos(th)*1.,b*w],-1)
T.lembar('umban__tali_umban',kb,np.linspace(-1,1,33),np.linspace(-1,1,13),0.,.0028,lambda Q:Q-np.array([0,yk-.012,0])); T.bola('umban__batu',[0,yk-.012,0],.0265,(1,1,1.02),3)
S=Kaku(); SP=scutum(.50,.80,0.,'lonjong',p=2.1); qp=perisai_siap(S,SP,muka='muka',dalam='kayu_perisai')
Z.ikut=dict(rambut='tunik',janggut='tunik')
Z.selesai(['tunik','sabuk','pedang','jubah','umban','perisai'],'jubah',kanan=dict(K=T,grup='umban',nama='umban',r=.0060,titik=(-.34,-.62,.14),poros=(.0,1.,.0)),perisai=qp)
