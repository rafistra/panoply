# Prajurit dan atlet dari makam Lanuvium: zirah berotot berselangka, helm berwajah, pedang melengkung, cakram lempar
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/roman/kit.py').read(),'roman/kit.py','exec'))
Z=Zirah('lanuvium'); K=Z.K
Z.bahan('besi','besi_tempa','besi_gelap','besi_terang','perunggu','perunggu_terang','linen','linen_cawat','kulit_sabuk','tali_kulit','kulit_sarung','sol','kayu_tombak','kayu_gagang','kayu','kayu_perisai','tali_pegangan','tepi_perisai','kulit','tepi_sepatu','kuningan','tulang_gagang','gelap','perak','emas_sepuh','gading',wol_tunik='wol_halus #e5dcc6',garis_ungu='pita #7a2f4a',kulit_sepatu='kulit #4a2e1e',surai='rambut #1f1a18',bulu_putih='polos #e6e0d2',besi_bilah='besi #a7adb0',cakram='perunggu_terang #a9824a')
Z.sepatu_tali('sepatu','kulit_sepatu',tinggi=.080)
Z.tunika(hem=-.945,lengan=.17,tepi='garis_ungu',tepi_w=.010,tepi_di=('hem','lengan'))
Z.sabuk('sabuk','kulit_sabuk',y=-.690,w=.0350,ujung=0); nk=74
for j in range(5): P_=np.array([Z.Sb(2*np.pi*(i+.5*(j%2))/nk,-.80+.40*j,Z.sabuk_teb+.0006) for i in range(nk)]).reshape(-1,3); [K.bola('sabuk__perunggu_terang',p,.0046,(1,1,1),1) for p in P_]
p=np.asarray(Z.Sb(0.,0.,Z.sabuk_teb+.003)).reshape(3); bubut(K,'sabuk__perunggu_terang',[0,.0008,.004,.0052,.0035,.0035,.008,.0085],[.0004,.0395,.0400,.0370,.0330,.014,.008,.0004],40,R=np.stack([[1.,0,0],[0,0,1.],[0,-1.,0]],1),T=p)
b='perunggu_terang'; otot_perunggu(Z,'zirah',b,y0=-.585,ptera=None,bahu=False,turun=.075,y_leher=-.235,k=1.15); F=Z.muka_badan(1); q='zirah__'+b
for sg in(1,-1):
    e=np.linspace(0,1,15); K.pipa(q,F(sg*(.022+.078*e),-.262+.016*e-.006*np.sin(np.pi*e),.0005),.0062*np.sin(np.pi*np.clip(.15+e*.80,0,1))**.7,ns=8)      # tulang selangka
    c=F(np.array([sg*.066]),np.array([-.352]),.0005)[0]; bubut(K,q,[0,.001,.004,.008,.0085],[.0095,.0092,.0055,.0022,.0004],18,R=np.stack([[1.,0,0],[0,0,1.],[0,-1.,0]],1),T=c)
    for i in range(6): e=np.linspace(0,1,9); K.pipa(q,F(sg*(.088+.040*e+.004*i*0),-.415-.021*i+.016*e,.0002),.0038*np.sin(np.pi*np.clip(.12+.76*e,0,1)),ns=6)
t=np.linspace(-1.28,1.28,61); x=.150*np.sin(t); yb=-.585-.075*np.clip(np.cos(t),0,1)**3; Pq=F(x,yb+.012,.0010); K.pipa('zirah__perunggu',Pq+np.stack([0*t,.0011*np.sin(np.arange(61)*2.1),0*t],1),.0017,ns=6); paku(K,'zirah__perunggu',F(x[::3],yb[::3]+.022,.0010),np.repeat([[0,0,1.]],len(x[::3]),0),.0026,.0016)
HB_=Z._lidah_bahu('zirah',b,x=.090,lebar=.030,y0=-.290,a0=20,a1=150,teb=.0018,kaku=.6,gulung=b)
K2=Kaku()
for sg,G in HB_.items():
    for e0 in(.012,.985): u=np.linspace(-1,1,9); K2.pipa('zirah__perunggu',G(.86*u,0*u+e0,.0026),.0034,ns=8)
    for u0 in(-.86,.86): [K2.bola('zirah__perunggu',G(u0,e0,.0022),.0017,(1,1,1),1) for e0 in np.linspace(.05,.95,26)]
for n_,m in K2.hasil().items():      # paku ikut lentur titik demi titik, sama seperti tali bahunya
    m=tuple(np.asarray(a) for a in m[:3])+(np.zeros((len(m[0]),2)),); w_=bobot_titik(m[0])
    if n_ in Z.J: w0=Z.W[n_] if isinstance(Z.W.get(n_),np.ndarray) else bobot_titik(np.asarray(Z.J[n_][0])); j=Z.J[n_]; Z.J[n_]=sambung([j[:4] if len(j)>3 else tuple(j[:3])+(np.zeros((len(j[0]),2)),),m]); Z.W[n_]=np.concatenate([w0,w_])
    else: Z.J[n_]=m; Z.W[n_]=w_
Z.tambah_medan(('zirah__',))
KP=Kaku(); LB=.58; lb=[(0,.0185),(.25,.0175),(.52,.0235),(.72,.0340),(.88,.0250),(1,.0030)]; g=sarung_pedang(KP,LB,lb,YB=.016,RC=-.95,kulit='kulit_sarung',logam='perunggu',gelang=(.05,.20),ujung=.060,nm='pedang',gelang_h=.006,ujung_w=.004)
balok(KP,'pedang__tulang_gagang',np.array([-.078,-.070,-.045,-.020,.0,.010]),np.array([.011,.0145,.0125,.0128,.0140,.0150]),np.array([.0085,.0100,.0095,.0095,.0100,.0105]),2.4,nn=18); balok(KP,'pedang__besi_tempa',np.array([.008,.010,.018,.020]),np.array([.020,.022,.022,.020]),np.array([.011,.012,.012,.011]),2.6,nn=18); KP.pipa('pedang__besi_tempa',Cs(range(6),np.array([[.018,.014,0],[.044,.002,0],[.050,-.030,0],[.046,-.062,0],[.026,-.084,0],[.0,-.080,0]]))(np.linspace(0,5,26)),.0034,ns=8)
Z.telamon(KP,g,w=.0100)
H=Helm(Z,AX=.1050,AF=.1180,AB=.1200,Yb=.036,Yt=.176,pang=2.1,profil=PROFIL_BULAT); H.kubah(b,gulung=.0016); q=H.tahap('pinggiran',40,(0,-.05,0)); a=np.linspace(-np.pi,np.pi,181)[:-1]; K.pipa(f'{q}__{b}',H(a,0*a+.022,.0055),.0068,True,ns=12)
for j,(r_,y_) in enumerate(((.0118,.0035),(.0124,-.0020),(.0108,-.0070))): [K.bola(f'{q}__{b}',H(2*np.pi*(i+.5*(j%2))/78,.022,r_)+[0,y_,0],.0036,(1,1.15,.9),1) for i in range(78)]
q=H.tahap('dahi',20,(0,.03,.12)); e=np.linspace(0,1,31)
for d in(0,.0085):
    for sg in(1,-1): K.pipa(f'{q}__{b}',H(W(sg*(88-86*e)),.150+d/H.LP+.33*np.sin(np.pi/2*e)**1.15-.03*np.exp(-((e-1)/.08)**2),.0012),.0030 if d==0 else .0020,ns=7)
qh=H.tahap('hias',17,(0,.02,.12)); wk=-.0
for sg in(1,-1):      # wajah kecil di dahi: alis, mata, hidung
    K.pipa(f'{qh}__perak',H(W(sg*(5+27*e)),.330+.055*np.sin(np.pi*np.clip(e*1.05,0,1))-.045*e,.0012),.0026*np.interp(e,[0,.15,.8,1],[.6,1,1,.3]),ns=6)
    c=H(W(sg*17),.255,.0006); n_=H.n(W(sg*17),.255); ux=u_(np.cross([0,1.,0],n_)); uy=np.cross(n_,ux); R_=np.stack([ux,uy,n_],1); k=Kaku(); k.bola(f'{qh}__gading',[0,0,0],.0118,(1.05,.72,.36),2); k.bola(f'{qh}__gelap',[0,0,.0034],.0046,(1,1,.45),2); k.pipa(f'{qh}__emas_sepuh',np.stack([.0130*np.cos(a[::5]),.0092*np.sin(a[::5]),0*a[::5]+.0006],1),.0011,True,ns=5); k.pipa(f'{qh}__perak',np.stack([.0055*np.cos(a[::8]),.0055*np.sin(a[::8]),0*a[::8]+.0040],1),.0007,True,ns=4); [K.tambah(n2,putar(m,R_,c)) for n2,m in k.hasil().items()]
    an=np.linspace(0,1,40); rr=.016*(1-.86*an); K.pipa(f'{qh}__perak',H(W(sg*46)+sg*rr*np.sin(an*3.5*np.pi)/.11,.44+rr*np.cos(an*3.5*np.pi)/H.LP,.0010),.0013*(1-.4*an),ns=5); K.bola(f'{qh}__perak',H(W(sg*46),.44,.0016),.0030,(1,1,.7),1)
K.pipa(f'{qh}__perak',H(0*e[:13],np.linspace(.345,.190,13),.0010),np.linspace(.0022,.0042,13),ns=6)
H.jambul_sikat('surai',tinggi=.115,lebar=.011,f0=.50,ekor=.12,alas='perak',dudukan=.012,n=720,r=.0023); H.bulu_samping('bulu_putih',tinggi=.20,t=90,f=.46,logam='perak',nm='jambul',lb=.017,condong=.25,lengkung=.35)
q='kabuto_jambul__perak'
for sg in(1,-1): z0=H.CZ+H.condong; c=H.pusat(.0); K.pipa(q,np.array([c+[0,.0,sg*.030],c+[0,.018,sg*.030],c+[0,.020,sg*.044]]),.0026,ns=7)
T=Kaku(); b_=hasta(T,L=1.90,mata=.18)
C=Kaku(); R=.1155; xo=.215      # cakram lempar digantung pada simpul tali kulit
bubut(C,'kantong__cakram',[-.0050,-.0048,-.0030,.0030,.0048,.0050],[.0006,.082,R,R,.082,.0006],72,R=np.stack([[1.,0,0],[0,0,1.],[0,-1.,0]],1),T=np.array([xo,0,0]))
def fc(s_): return lambda x,y,o=0.:(lambda x,y,o:np.stack([xo-y,x*1.,s_*(.0050+o)],-1))(*KET(x,y,o))
KV=Kanvas(.20,.20,px=900); KV.orang((0,-.070),.135,rok=.04,v=170,kanan=((.20,.80),(.30,1.05)),kiri=((-.16,.62),(-.20,.46))); KV.bulat((.045,.073),.013,200)
for s_ in(1,-1): relief_warna(C,'kantong',fc(s_),KV,'perunggu',tinggi=.0016,n=(80,80)); C.pipa('kantong__perunggu',np.stack([xo+.100*np.cos(a),.100*np.sin(a),0*a+s_*.0040],1),.0010,True,ns=4)
for s_ in(1,-1): e=np.linspace(0,1,24); C.pipa('kantong__tali_kulit',np.stack([.004+(xo-.012)*e+ (R+.000)*np.clip(e-.55,0,1)*0,s_*(.030*np.sin(np.pi*e*.5)+.0865*np.clip((e-.30)/.70,0,1)**1.3),0*e+.0085*s_*ss((e-.35)/.3)],1),.0026,ns=6)
for z in(.0078,-.0078): C.pipa('kantong__tali_kulit',np.array([[xo-.013,y,z] for y in np.linspace(-.1165,.1165,17)]),.0024,ns=6)
for s_ in(1,-1): C.pipa('kantong__tali_kulit',np.array([[xo-.013,s_*.1165,-.0078],[xo-.013,s_*.1195,0],[xo-.013,s_*.1165,.0078]]),.0024,ns=6)
C.pipa('kantong__tali_kulit',np.array([[.0,y,0] for y in(-.034,-.020,0,.020,.034)]),np.array([.0028,.0058,.0060,.0058,.0028]),ns=8)
p=np.asarray(Z.Sb(W(-142),-.4,.034)).reshape(3); bubut(K,'kantong__kulit',p[1]+np.array([.012,.010,.000,-.010,-.030,-.058,-.082,-.094,-.096]),[.0100,.0125,.0095,.0110,.0240,.0320,.0265,.0100,.0006],20,T=np.array([p[0],0,p[2]])); aa=np.linspace(0,2*np.pi,21)[:-1]; K.pipa('kantong__perunggu_terang',np.stack([p[0]+.0115*np.cos(aa),0*aa+p[1],p[2]+.0115*np.sin(aa)],1),.0026,True,ns=7); pb=np.asarray(Z.Sb(W(-142),.9,.006)).reshape(3); K.pipa('kantong__tali_kulit',np.array([p+[0,.004,0],(p+pb)/2+[0,.016,0],pb,np.asarray(Z.Sb(W(-142),.2,.005)).reshape(3)]),.0026,ns=6)
Z.selesai(['tunik','sepatu','sabuk','zirah','pedang','helm','tombak','kantong'],'helm',kanan=dict(K=T,grup='tombak',nama='tombak',r=.0125,titik=(-.40,-.52,.215),lantai=b_),kiri=dict(K=C,grup='kantong',nama='cakram',r=.0075,titik=(.385,-.700,.08),poros=(.05,.05,1.),mata=(0,-1.,0)))
