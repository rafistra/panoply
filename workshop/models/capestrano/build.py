# Prajurit Capestrano, Abruzzo, pertengahan abad ke-6 SM: topi sangat lebar berjambul, topeng, cakram dada dan punggung, celemek bertepi meander, pedang miring di dada, kapak, dua lembing
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/europe/iron.py').read(),'europe/iron.py','exec'))
Z=Zirah('capestrano'); K=Z.K; D=AS(Z)
CL=lambda v:np.interp(np.asarray(v,float),[0,.15,.35,.55,.72,.86,.95,1],[.128,.134,.128,.106,.076,.046,.024,.010]); CB=lambda v:.040*np.sqrt(np.clip(np.interp(np.asarray(v,float),[0,.2,.45,.75,1],[.75,1.,.90,.35,.01]),0,1))
gambar_celemek(D+'apron.jpg',CL,.190); gambar_celemek(D+'plate.jpg',CB,.085,d0=.003,d1=.013,P_=.0135); meander(D+'crest.jpg',dasar='#e4d6b4',garis_='#8e2f22',n=6)
ub=lambda f:dict(jenis='ubin',peta=f,kasar=.85)
Z.bahan('besi','perunggu','perunggu_terang','linen','tali_kulit','sol','kayu_tombak','gading','kulit_sabuk',kain='linen #ddd2b8',tali_merah='polos #8a3526',tali_pucat='polos #c9b38c',kulit_merah='kulit #8a3a28',kulit_celemek='kulit #a07a4e',muka_celemek=ub('apron.jpg'),muka_kecil=ub('plate.jpg'),muka_jambul=ub('crest.jpg'),topi='kulit #a5835a',topi_bawah='kulit #8c6c48',tepi_topi='kulit #5d3f29',topeng_='kulit #cdb78c',jambul_='rambut #7c2f22',damar='polos #b5702a',kulit_sarung='kulit #6a3a26')
rok(Z,'cawat','kain',hem=-.885,y0=-.612,tebal=.0042,longgar=.002,kibar=.030,lipat=.014,nl=11)
Z.sandal('sandal',naik=.040); tali_mata_kaki(Z,'sandal','tali_kulit')
for sg,(nama,ttk) in enumerate((('a',[(-.014,-.398,.10),(-.050,-.305,.09),(-.088,-.215,.045),(-.098,-.168,-.030),(-.090,-.215,-.10),(-.062,-.320,-.14),(-.035,-.395,-.14)]),('b',[(.026,-.272,.09),(.062,-.215,.055),(.094,-.167,-.030),(.082,-.215,-.10),(.030,-.285,-.14)]))): tali_dada(Z,'cakram','kulit_merah',ttk,w=.0125,tali=4,bahan_tali='tali_pucat' if sg else 'tali_merah')
tali_dada(Z,'cakram','tali_merah',[(.034,-.326,.10),(.105,-.392,.075),(.158,-.430,-.02),(.115,-.400,-.11),(.034,-.320,-.14)],w=.0065,teb=.0030)
p,n=Z.cakram_badan('cakram','perunggu_terang',4.,-.300,r=.063,cembung=.0032,tepi=.009); pb,nb_=Z.cakram_badan('cakram','perunggu_terang',176.,-.300,r=.058,cembung=.0032,tepi=.009)
for c,m,r_,sb_ in((p,n,.063,-45),(pb,nb_,.058,-135)):
    u=u_(np.cross([0,1.,0],m)); v=np.cross(m,u); e=np.linspace(0,2*np.pi,49)[:-1]; K.pipa('cakram__perunggu',c+m*.0020+(r_-.0045)*(np.cos(e)[:,None]*u+np.sin(e)[:,None]*v),.0048,True,ns=8)
    for a in(135,sb_): q=c+m*.0022+(r_+.0035)*(np.cos(W(a))*u+np.sin(W(a))*v); K.pipa('cakram__perunggu',q+.0062*(np.cos(e[::4])[:,None]*u+np.sin(e[::4])[:,None]*v),.0022,True,ns=6)
Z.tambah_medan(('cakram__perunggu',))
for t,y in((-8.,-.398),(192.,-.398)):
    c,m=Z.cakram_badan('cakram','kulit_merah',t,y,r=.025,cembung=.002,tepi=.004,o=.0006); u=u_(np.cross([0,1.,0],m)); v=np.cross(m,u); paku(K,'cakram__perunggu',np.stack([c+m*.0030+.012*(np.cos(a)*u+np.sin(a)*v) for a in W(np.array([30,150,270]))]),m,.0030,.0018)
Z.tambah_medan(('cakram__',))
Z.kalung('torque','perunggu',y=-.142,r=.0046); Z.kalung('torque','perunggu',y=-.152,r=.0046); Z.kalung('torque','perunggu',y=-.162,r=.0046)
q=Z._titik_dada(0.,-.196); balok(K,'torque__perunggu_terang',np.linspace(-.017,.017,5),.0145,.0020,8.,nn=16,ke=lambda Q:np.asarray(Q)+np.array([0,-.196,q[2]+.0030])); K.pipa('torque__perunggu',np.array([[0,-.178,q[2]+.0035],[0,-.188,q[2]+.0040]]),.0030,ns=6)
Z.sabuk('sabuk','kulit_sabuk',y=-.622,w=.0330,tebal=.0034,ujung=0)
a=np.linspace(0,2*np.pi,121); [K.pipa('sabuk__tali_pucat' if i%2 else 'sabuk__tali_merah',Z.Sb(a[:-1],0*a[:-1]+v,.0042),.0058,True,ns=8) for i,v in enumerate(np.linspace(-.82,.82,5))]
Z.tambah_medan(('sabuk__',))
celemek_keras(Z,'sabuk','kulit_celemek','muka_celemek',CL,-.644,-.834); celemek_keras(Z,'sabuk','kulit_celemek','muka_kecil',CB,-.650,-.735,t0=180.)
Z.tambah_medan(('sabuk__',))
pita_lengan(Z,'gelang','kulit_merah',.100,.125,sisi=(-1,)); F1=pita_lengan(Z,'gelang','kulit_merah',.088,.108,sisi=(1,)); F2=pita_lengan(Z,'gelang','perunggu',.130,.152,sisi=(1,),tepi='perunggu_terang')
K2=Kaku(); [K2.pipa('gelang__damar',np.array([F2(t,.5,.0040),F2(t,1.,.0045),F2(t,1.45,.0045)]),np.array([.0030,.0042,.0062]),ns=8) for t in np.linspace(0,2*np.pi,9)[:-1]]; ke_paket(Z,K2)
H=Helm(Z,AX=.0960,AF=.1140,AB=.1160,Yb=.058,Yt=.160,pang=2.,profil=[(0,1),(.25,.975),(.50,.875),(.70,.715),(.86,.50),(.95,.29),(1,.03)])
H.kubah('topi',gulung=0); yb=topi_lebar(H,'topi',R=.325,tepi='tepi_topi',bawah='topi_bawah'); jambul_kipas(H,'jambul_','topi',yb+.005,.325,muka='muka_jambul')
H.topeng('topeng_',y0=-.118,y1=.050,sudut=74.,jarak=.0070,teb=.0018,mata=((.032,-.002),(.0150,.0062)),tepi='topeng_',gulung=.0016,relief=lambda x,y:.0030*np.exp(-((y-.020+.10*(np.abs(x)-.030)**2/.03)/.0042)**2)*(np.abs(x)>.010)*(np.abs(x)<.052)+.0034*np.exp(-(x/.0075)**2)*np.clip((y+.046)/.01,0,1)*np.clip((.018-y)/.01,0,1)+.0030*np.exp(-((y+.0635)/.0034)**2-(x/.020)**4)+.0032*np.exp(-((y+.0745)/.0040)**2-(x/.017)**4)-.0020*np.exp(-((y+.0690)/.0012)**2-(x/.021)**4))
for y in(-.030,.036): a=np.linspace(W(66),2*np.pi-W(66),61); d=np.stack([np.sin(a),0*a,np.cos(a)],1); c=np.stack([0*a,0*a+y,0*a-.010],1); R=radius(np.minimum(Z.B,.2),Z.lo,Z.h,c,d,.20); R=np.maximum(N.gaussian_filter1d(R,3,mode='nearest'),R); K.pipa(H.tahap('topeng',12,[0,0,.16])+'__tali_kulit',c+d*(R+.0022)[:,None],.0022,ns=6)      # tali topeng di belakang kepala
LB=.58; lb=[(0,.0205),(.5,.0190),(.85,.0150),(1,.0080)]
KP=Kaku(); g=sarung_pedang(KP,LB,lb,logam='perunggu',gelang=(.06,.20),nm='pedang',gelang_h=.010,ujung=.050,cincin=False,tt=.0070); gagang_pedang(KP,'pedang__gading',GP=.046,lilit=0,w=.0125,t=.0095)
for y in(-.030,0.,.030): KP.pipa('pedang__perunggu',np.stack([.0130*np.cos(a[:-1:6]),0*a[:-1:6]+y,.0100*np.sin(a[:-1:6])],1),.0018,True,ns=6)
palang_pedang(KP,'pedang__perunggu',.008,L=.046,h=.0100,t=.0100,ujung=1.4); palang_pedang(KP,'pedang__perunggu',-.052,L=.032,h=.0065,t=.0100,turun=-.010)
yc=.020+LB+.008      # ujung sarung berkerawang setengah lingkaran
for r_ in(.020,.046): e=np.linspace(0,np.pi,25); KP.pipa('pedang__perunggu',np.stack([r_*np.cos(e),yc+r_*np.sin(e),0*e],1),.0034,ns=7)
KP.pipa('pedang__perunggu',np.array([[-.050,yc,0],[0,yc,0],[.050,yc,0]]),.0042,ns=8)
for b in W(np.array([30,65,90,115,150])): KP.pipa('pedang__perunggu',np.array([[.012*np.cos(b),yc+.012*np.sin(b),0],[.046*np.cos(b),yc+.046*np.sin(b),0]]),.0028,ns=6)
for b in W(np.array([0,45,90,135,180])): KP.bola('pedang__perunggu',[.047*np.cos(b),yc+.047*np.sin(b),0],.0062,(1,1,.8),2)
balok(KP,'pedang__kulit_sarung',np.linspace(.060,.245,9),np.interp(np.linspace(0,1,9),[0,.8,1],[.0085,.0080,.0045]),.0050,4.,z=.0118); gagang_pedang(KP,'pedang__gading',GP=.022,lilit=0,w=.0060,t=.0044) if False else balok(KP,'pedang__gading',np.linspace(.028,.061,5),.0062,.0045,3.,z=.0118)
R_,T_=pasang_dada(Z,KP,(-.118,-.250),(.108,-.735)); ob=lambda q:R_@np.asarray(q,float)+T_
def ikat_(s0,tuju,w=.0045):      # tali pendek dari gelang sarung ke tali dada atau sabuk
    wk=.0265; c=np.array([ob([x,s0,z]) for x,z in((-wk,0),(-wk*.7,.0125),(0,.0150),(wk*.7,.0125),(wk,0),(wk*.7,-.0105),(0,-.0110),(-wk*.7,-.0105),(-wk,0))]); K.isi('pedang__tali_kulit',[Sj.pita(Cs(np.arange(9),c)(np.linspace(0,8,41)),np.repeat([R_[:,1]],41,0),.0020,w)])
    a0=ob([wk,s0,0]) if tuju[0]>ob([0,s0,0])[0] else ob([-wk,s0,0]); b0=np.array(tuju,float); m_=(a0+b0)/2; r_=Z._titik_dada(m_[0],m_[1])[2]; m_[2]=max(m_[2],r_+.003); K.pipa('pedang__tali_kulit',np.array([a0,m_,b0]),.0028,ns=6)
f1=Z._titik_dada(-.030,-.402); ikat_(.085,f1); f2=Z._titik_dada(-.085,-.622); ikat_(.400,f2)
S=Kaku(); dua_berbeda(S,[(lambda q:tombak_lengkap(q,-.560,.56,.19,.0090,'tombak',bentuk=((0,.12,.24,.42,.80,1),(.0070,.0075,.0140,.0180,.0095,.0006)),besi='besi'),0.),(lambda q:tombak_lengkap(q,-.560,.50,.18,.0090,'tombak',bentuk=((0,.12,.24,.42,.80,1),(.0070,.0075,.0140,.0180,.0095,.0006)),besi='besi'),0.)],.0092)
L_=Kaku(); [L_.tambah(k.replace('tombak__','lembing__',1),m) for k,m in S.hasil().items()]
T=Kaku(); kapak(T,'kapak',yk=.300,YP=-.220,r=.0125,logam='besi',kayu='kayu_tombak',depan=.105,atas=.040,bawah=.056,leher=.022,belakang=.018)
Z.selesai(['cawat','sandal','cakram','torque','sabuk','gelang','helm','pedang','lembing','kapak'],'pedang',kanan=dict(K=T,grup='kapak',nama='kapak',r=.0127,titik=(-.335,-.54,.215),poros=(-.10,1,.12),mata=(-.10,0,1.)),kiri=dict(K=L_,grup='lembing',nama='lembing',r=.0160,titik=(.40,-.54,.190),poros=(.03,1.,.02)))
