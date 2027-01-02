# Katafrak Parthia di Carrhae 53 SM: zirah pelat Khalchayan, corong leher, gelang lengan dan kaki, helm Nisa, tombak panjang
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/roman/kit.py').read(),'roman/kit.py','exec'))
Z=Zirah('parthia'); K=Z.K
Z.bahan('besi','besi_tempa','besi_gelap','besi_terang','perunggu','perunggu_terang','linen','linen_cawat','kulit_sabuk','tali_kulit','kulit_sarung','sol','kayu_tombak','kayu_gagang','kayu','kayu_perisai','tali_pegangan','tepi_perisai','kulit','tepi_sepatu','kuningan','tulang_gagang','gelap','rambut_kepala',wol_celana='wol_halus #94452f',wol_jaket='wol_halus #2c3c5e',pita_krem='pita #d5c39c',kulit_bot='kulit #6a4630',tali_zirah='kulit #6b4a30',besi_putih='besi_terang #c3c5c6',tali_merah='pita #a32a22',sarung_merah='kulit #6e2620',kulit_mentah='kulit #a98a5c')
Z.celana('celana','wol_celana',gombrong=.006)
Z.sepatu_tali('sepatu','kulit_bot',tinggi=.095)
Z.baju('jaket','wol_jaket',hem=-.985,lengan=.515,lengan_prof=[(0,.003),(.20,.004),(.40,.003),(.515,.003)],tepi='pita_krem',tepi_w=.016,tepi_di=('hem','lengan'),kibar=.020,lipat=.010,ikat=-.600)
Z.bilah_kaki('kaki','besi',-.905,-1.505,25,sudut=158,teb=.0012,lebih=.0050,ke_atas=True,tumpang=1.30,cembung=.0016,tali='tali_zirah')
cel=lambda p:(np.abs(p[:,0])<.016)&(p[:,1]<-.700)
B0=Z.B; Z.B=(N.gaussian_filter(B0,1.5)-.0034).astype(F4); Z.kunci=hashlib.sha1((Z.kunci+'ruang_lempeng').encode()).hexdigest()      # beri jarak supaya jaket tidak menembus lempeng
Z.badan_lempeng('zirah','besi',-.870,-.205,w=.0600,h=.110,step=.0950,jenis='lamelar',teb=.0014,celah=cel,tali='tali_zirah',cembung=.0022,lengan_batas=.142,nt=5); Z.B=B0
for sg in(1,-1): Z.tali_bahu('zirah','kulit_mentah',x=sg*.085 if False else .085,y0=-.290,lebar=.025,teb=.0034,logam='perunggu_terang') if sg>0 else None
Z.tambah_medan(('zirah__',))
# corong leher: sempit di pangkal, melebar ke atas, rendah di depan
a=np.linspace(-np.pi,np.pi,97); CZ=-.022
def corong(t,v,o=0.): t,v,o=KET(t,v,o); v=np.clip(v,0,1); k=(1-np.cos(t))/2; rb=.092+.016*np.abs(np.sin(t)); ra=.140+.006*np.abs(np.sin(t)); y0=-.172+.030*k-.012*np.abs(np.sin(t))*0; h=.066+.072*k; r=rb+(ra-rb)*(.35*v+.65*v**1.6)+o; return np.stack([r*np.sin(t),y0+h*v,CZ+r*np.cos(t)],-1)
K.lembar('leher__besi',corong,a,np.linspace(0,1,15),-.0008,.0010,lambda Q:Q*[1,0,1]-np.array([0,0,Z.CZ])); K.pipa('leher__besi',corong(a[:-1],0*a[:-1]+1.,.001),.0042,True,ns=9); K.pipa('leher__besi',corong(a[:-1],0*a[:-1],.001),.0030,True,ns=7)
for t0 in(45,135,-45,-135): v=np.linspace(.04,.96,9); K.pipa('leher__besi_tempa',corong(W(t0)+0*v,v,.0016),.0026,ns=6); paku(K,'leher__besi_tempa',corong(W(t0)+.05,np.array([.25,.70]),.0014),u_(corong(W(t0)+.05,np.array([.25,.70]),.01)-corong(W(t0)+.05,np.array([.25,.70]),0.)),.0034,.0022)
Z.gelang_lengan('lengan','besi',-.010,ALL-.018,15,sudut=168,teb=.0013,naik=.0045,tumpang=1.28,cembung=.0020,kembang=.006)
Z.sabuk('sabuk','kulit_sabuk',y=-.610,w=.0200,ujung=0)
for sg in(1,-1): p=np.asarray(Z.Sb(W(sg*12),0.,Z.sabuk_teb+.001)).reshape(3); n_=u_(p*[1,0,1]-[0,0,Z.CZ]); ux=u_(np.cross([0,1.,0],n_)); bubut(K,'sabuk__perunggu_terang',[-.001,0,.003,.0042,.0028,.0042,.0050],[.0002,.0250,.0250,.0225,.0185,.0100,.0003],32,R=np.stack([ux,n_,np.cross(ux,n_)],1),T=p)
b='besi_putih'; H=Helm(Z,AX=.0980,AF=.1180,AB=.1230,Yb=.036,Yt=.178,pang=2.2,profil=PROFIL_BULAT,rim=lambda t:-.040*ss((q_(t)-100)/45)); H.kubah(b,gulung=.0018)
H.jambul_sisir(b,tinggi=.034,tebal=.0075,f0=.10,nm='rusuk',urut=10,profil=lambda u:np.interp(u,[0,.10,.35,.65,.90,1],[.05,.55,1,1,.55,.05]))
t=np.linspace(0,np.pi,61)
for o_,df in((0,0.),(0,.045)):
    for sg in(1,-1): f=np.interp(np.degrees(t),[0,40,85,125,180],[.44,.25,.14,.16,.18])+df; H.garis_kubah(b,sg*t,f,.0026,nm='kubah')
H.pinggiran(b,lebar=lambda t:.026+.006*(np.cos(t)>0)*np.cos(t),turun=lambda t,v:.018*v,nm='pinggiran',nu=121,nv=9,gulung=.0022,teb=.0016)
def dek(Kc,G,q):
    e=np.linspace(0,1,7); P=np.array([G(np.array(x),np.array(y)) for x,y in((.0,.55),(.22,.30),(-.18,.10),(.20,-.12),(-.04,-.42))]); Kc.pipa(f'{q}__{b}',P+[.0022,0,0],np.array([.0010,.0030,.0036,.0030,.0008]),ns=6)
    for s_ in(1,-1): [Kc.pipa(f'{q}__{b}',np.array([G(np.array(s_*.10),np.array(.05)),G(np.array(s_*(.42+.05*k)),np.array(.26-.13*k)),G(np.array(s_*(.70-.05*k)),np.array(.40-.20*k))])+[.0020,0,0],np.array([.0022,.0024,.0006]),ns=5) for k in range(4)]
    p=G(np.array(0.),np.array(-.92)); Kc.bola(f'{q}__perunggu_terang',p+[.003,0,0],.0062,(.8,1,1),2)
H.pipi(b,panjang=.112,engsel='perunggu',dekor=dek,profil=((0,.026),(.15,.034),(.38,.036),(.55,.041),(.66,.030),(.85,.024),(.95,.018),(1,.008)),tengah=((0,-.006),(.4,.002),(.7,.012),(1,.022)))
KP=Kaku(); LB=.85; g=sarung_pedang(KP,LB,[(0,.0245),(.8,.0230),(.97,.0180),(1,.0080)],kulit='sarung_merah',logam='perunggu',gelang=(.08,.24),ujung=.050,nm='pedang',gelang_h=.007); gagang_sarung(KP,'pedang__tulang_gagang',GP=0.072); palang_pedang(KP,'pedang__besi_tempa',.010,L=.036,h=.0050,t=.0100); bubut(KP,'pedang__perunggu',[-.089,-.087,-.081,-.075,-.068],[.0006,.014,.019,.016,.008],20); Z.gantung(KP,g,sisi=1,pit=(62,70),yaw=(-8,0),zz=(-.03,.01,.04))
T=Kaku(); b_=hasta(T,L=3.60,bawah=-1.20,mata=.35,r=.0175,bentuk=((0,.16,.26,.46,.80,1),(.0140,.0150,.0210,.0240,.0165,.0008)))
Z.rambut(janggut=True,nm='janggut',tebal=.0055)
Z.ikut=dict(janggut='jaket')
Z.selesai(['celana','sepatu','jaket','kaki','zirah','leher','lengan','sabuk','helm','pedang','tombak'],'pedang',kanan=dict(K=T,grup='tombak',nama='tombak panjang',r=.0175,titik=(-.42,-.50,.235),lantai=b_))
