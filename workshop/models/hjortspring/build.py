# Prajurit dari temuan Hjortspring, Als, sekitar 350 SM: perisai papan berbos kumparan, lembing besi dan tulang, pedang bermata satu; pakaian menurut temuan rawa sezaman
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/europe/iron.py').read(),'europe/iron.py','exec'))
Z=Zirah('hjortspring'); K=Z.K; gambar_papan(AS(Z)+'shield.jpg')
Z.bahan('besi','besi_gelap','perunggu','kulit_sabuk','tali_kulit','sol','tepi_sepatu','gagang','tali_pegangan',tulang='polos #d8cba6',sepatu_kulit='kulit #6a4a30',wol_cokelat='wol #6f5238',pita_gelap='pita #3e2f25',wol_lilit='wol #8d8069',tali_wol='polos #4a3628',kulit_domba='bulu #6d5440',kulit_dalam='kulit #b89a73',kulit_topi='kulit #7a5c3e',bulu_dalam='polos #a8926c',kayu_tombak='kayu #a98a5e',papan='kayu #b79a6b',muka=dict(jenis='ubin',peta='shield.jpg',kasar=.82),tepi_perisai='kayu #94754a',bos='kayu #a3834f',sambungan='polos #5d482f',kayu_sarung='kayu #b39a72',rambut_kepala='rambut #6e4f31')
Z.sepatu('sepatu','sepatu_kulit',tinggi=.060,tepi='tepi_sepatu')
pembalut(Z,'lilitan','wol_lilit',-1.185,-1.545,tali='tali_wol',putaran_=7,lebih=.0040,tebal=.0036,w=.0045,relief=lambda a,y:.0009*np.sin(y*260+a))
Z.baju('tunik','wol_cokelat',hem=-1.085,leher=-.130,lengan=.09,longgar=.004,lengan_prof=[(0,.004),(.09,.010)],kibar=.040,lipat=.022,nl=8,tepi='pita_gelap',tepi_w=.014,tepi_di=('hem','lengan','leher'),ikat=-.600)
Z.sabuk('sabuk','kulit_sabuk',y=-.600,w=.0150,logam='perunggu',ujung=.14)
LB=.55; lb=[(0,.0120),(.4,.0115),(.85,.0100),(.96,.0060),(1,.0004)]
KP=Kaku(); g=sarung_pedang(KP,LB,lb,kulit='kayu_sarung',logam='besi',gelang=(.05,.17),nm='pedang',gelang_h=.006,ujung=.030,mulut=.016,tt=.0068,lebih=.0060,pang=3.2); gagang_pedang(KP,'pedang__gagang',GP=.050,lilit=0,w=.0120,t=.0095); palang_pedang(KP,'pedang__perunggu',.012,L=.019,h=.0060,t=.0095); bonggol(KP,'pedang__perunggu',-.050,'cakram',r=.013,t=.0075); Z.gantung(KP,g,sisi=1)
def hem(t): t=np.asarray(t,float); q=180-np.abs(t-180); return np.interp(q,[7,20,45,75,100,112,130,150,180],[-.215,-.275,-.335,-.365,-.375,-.400,-.880,-.955,-.975])
FS=jubah_bahu(Z,'jubah','kulit_domba',hem,t0=2.6,t1=357.4,y0=-.146,tebal=.0062,lipat=.005,lipat_depan=.0015,kembang=.035,naik=lambda t:.016*np.sin(np.pi*np.clip((t-20)/320,0,1)),halangan=('pedang__',),simetris=True,siku=(.072,0.),dasar=.0022,ruang=.006)
pj=(FS(0.,.50)+FS(1.,.50))/2; nj=u_(np.array([0.,.45,1.])); jarum_leher_angsa(K,'jubah__perunggu',pj+nj*.0085,nj,L=.110,miring=8.)
Z.rambut(janggut=False,nm='rambut',tebal=.0060)
H=Helm(Z,AX=.0955,AF=.1120,AB=.1150,Yb=.022,Yt=.172,pang=2.0,profil=[(0,1),(.20,.99),(.42,.915),(.62,.765),(.80,.535),(.92,.29),(1,.03)],relief=lambda t,f:-.0026*np.exp(-(((t*4/np.pi+.5)%1-.5)/.085)**2)*np.clip((1-f)*4,0,1)+.0014*np.sin(f*17+3*np.sin(t*3))+.0010*np.sin(t*7+f*9))
H.kubah('kulit_topi',gulung=0); rg=np.random.default_rng(4); q=H.tahap('kubah',50,[0,.13,0])
t=np.linspace(-np.pi,np.pi,241)[:-1]      # bulu domba dari sisi dalam, terlihat di tepi topi
for lap in range(2): p=H(t+.013*lap,0*t+.012,.0016); d=np.stack([np.sin(t),0*t,np.cos(t)],-1); [K.pipa(f'{q}__bulu_dalam',np.array([a,a+e_*.0035+[0,-.004,0],a+e_*(.0045+.003*r1)+[.004*(r2-.5),-.011-.004*r1,.002*(r2-.5)]]),np.array([.0026,.0026,.0006]),ns=4) for a,e_,r1,r2 in zip(p,d,rg.random(240),rg.random(240))]
H.tali_dagu('tali_kulit')
T=Kaku(); dua_berbeda(T,[(lambda q:tombak_lengkap(q,-1.10,.86,.31,.0100,'tombak',bentuk=((0,.14,.26,.44,.80,1),(.0080,.0085,.0230,.0330,.0160,.0006)),besi='besi_gelap'),0.),(lambda q:(tongkat(q,'tombak',-1.05,.80,.0088,.0078,bahan='kayu_tombak'),mata_tulang(q,'tombak__tulang',.770,.15,.0105)),0.)],.0098,polos_=True)
S0=Kaku(); SP=papan_bulat(.50,.88,sudut=.075,busur=.018,cekung=.010); dl,bl,HZ=perisai_bentuk(S0,SP,TK=.010,rt=.0052,uv=lambda u,v:np.stack([SP(u,v)[...,0]/.50+.5,.5-SP(u,v)[...,1]/.88],-1),tali='buang',paku_pegang=False); S0_=S0; S0=Kaku(); [S0.tambah(k,m) for k,m in S0_.hasil().items() if k!='perisai__buang']
bos_kumparan(S0,'perisai__bos',SP,L=.31,w=.040,h=.046)
zb=float(SP(0.,0.)[...,2])-.010; e=np.linspace(0,1,27); b_=ss(np.clip(np.sin(np.pi*e)*2.4,0,1)); S0.pipa('perisai__bos',np.stack([.088*np.cos(np.pi*e),0*e,(zb+.002)*(1-b_)+HZ[2]*b_],1),np.interp(e,[0,.15,.85,1],[.0120,.0098,.0098,.0120]),ns=11)      # gagang kayu melintang
S,dl,bl,HZ=rebah(S0,dl,bl,HZ)
Z.ikut=dict(rambut='helm')
Z.selesai(['sepatu','lilitan','tunik','sabuk','pedang','jubah','helm','tombak','perisai'],'helm',kanan=dict(K=T,grup='tombak',nama='tombak',r=.0160,titik=(-.40,-.52,.215),lantai=-1.112),perisai=dict(K=S,dalam=dl,belakang=bl,HZ=HZ,r=.0098,hadap=30,poros=([-1,.03,.0],[-.9,.03,.4],[-.8,.03,.6],[-1,.03,.25]),letak=([.30,-.50,.26],[.28,-.52,.22],[.33,-.52,.22],[.30,-.55,.26],[.34,-.50,.28]),putar_=range(-180,180,10)))
