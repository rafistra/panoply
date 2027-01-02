# Hoplites Korintus sekitar 640 SM menurut barisan kanan Vas Chigi: helm Korintus awal, zirah lonceng, perisai elang, dua tombak
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/greek/kit.py').read(),'greek/kit.py','exec'))
Z=Zirah('chigi'); K=Z.K
AS=f'assets/site/armours/chigi/'
im=kanvas(768,768,'#d9c592'); d=ImageDraw.Draw(im); W_=im.width; c=W_/2
import math
elang=[(.20,.47),(.155,.475),(.135,.50),(.150,.505),(.175,.515),(.215,.525),(.30,.545),(.37,.575),(.33,.66),(.325,.76),(.35,.855),(.41,.80),(.47,.72),(.535,.625),(.62,.600),(.72,.615),(.84,.655),(.845,.60),(.86,.55),(.74,.545),(.62,.520),(.56,.49),(.60,.39),(.60,.27),(.565,.155),(.50,.23),(.43,.33),(.385,.43),(.30,.455),(.25,.455)]
poli(im,elang,'#1c1613'); bulat(im,(.196,.490),.009,'#d9c592')
for k in range(6): t=k/5; garis(im,[(.40+.13*t-.01,.70-.10*t+.00),(.345+.03*t+.045*t,.80-.06*t)],'#e8dcbc',2); garis(im,[(.43+.11*t,.40+.05*t),(.50+.075*t,.25+.05*t)],'#e8dcbc',2)
for k in range(4): garis(im,[(.66,.560+.013*k),(.835,.575+.022*k)],'#e8dcbc',2)
garis(im,[(.36,.565),(.56,.615)],'#e8dcbc',2); garis(im,[(.39,.445),(.55,.495)],'#e8dcbc',2)
simpan_cat(im,AS+'shield.jpg',aus=.35)
Z.bahan('besi','besi_tempa','perunggu','perunggu_terang','linen','kulit_sabuk','tali_kulit','sol','kulit_perisai','tali_pegangan',wol_tunik='wol_halus #6c2433',kayu_tombak='kayu #7c4428' if 'kayu' in BAHAN else 'polos #7c4428',bulu_hitam='polos #1f1917',bulu_ungu='polos #6a2733',kotak_hitam='polos #221a17',dasar_pucat='polos #d9c592',muka=dict(jenis='ubin',peta='shield.jpg')) if 'BAHAN' in globals() else Z.bahan('besi','besi_tempa','perunggu','perunggu_terang','linen','kulit_sabuk','tali_kulit','sol','kulit_perisai','tali_pegangan','kayu_tombak',wol_tunik='wol_halus #6c2433',bulu_hitam='polos #1f1917',bulu_ungu='polos #6a2733',kotak_hitam='polos #221a17',dasar_pucat='polos #d9c592',muka=dict(jenis='ubin',peta='shield.jpg'))
Z.baju('tunik','wol_tunik',hem=-.930,leher=-.135,lengan=.10,longgar=.004,lengan_prof=[(0,.005),(.10,.012)],kibar=.036,lipat=.020,ikat=-.60)
Z.pelindung_kaki('betis','perunggu_terang',y0=-1.085,y1=-1.495,sudut=150,lebih=.0035,lutut=.010,relief=lambda a,x:.0035*g_(a,.12),tepi=.0016,jns_tepi='kotak_hitam')
Z.zirah_dada('zirah','perunggu_terang',y0=-.625,y_leher=-.235,y_ketiak=-.395,ruang=.007,teb=.0016,relief=lonceng(.6),kembang=.030,tepi=.0030,nu=97,nv=81); Z.tambah_medan(('zirah__',))
for y in(-.600,-.609): Z.pita_badan('zirah','perunggu',y-.0015,y+.0015,off=.0008,teb=.0016)
H=Helm(Z,AX=.1010,AF=.1230,AB=.1250,Yb=.040,Yt=.166,pang=2.1,profil=[(0,1),(.20,.985),(.42,.905),(.62,.77),(.80,.56),(.92,.34),(1,.03)])
H.kubah('perunggu_terang',gulung=0); H.dinding_garis('perunggu_terang',garis_korintus(tengkuk=.122,pipi=.140,celah=13.,hidung=.050,mata=(.018,.056),lekuk=.116,sudut_mata=42.,hl=4.),lu=lambda t,d:-.008*np.sin(np.clip(d/.12,0,1)*np.pi)*np.clip((q_(t)-100)/40,0,1)+.006*np.clip(1-q_(t)/50,0,1)*np.clip(d/.06,0,1)); H.tepi_garis('bulu_ungu',jarak=.004)
H.jambul_sikat('bulu_hitam',tinggi=.045,warna2='bulu_ungu')
T=Kaku(); q=Kaku(); tombak_lengkap(q,-1.10,1.00,.26,.0115,'tombak',besi='besi',kayu='kayu_tombak'); [T.tambah(n_,m) for n_,m in q.hasil().items()]
S=Kaku(); dl,bl,HZ=aspis(S,R=.40,dalam_=.085,bibir=.045,bibir_b='dasar_pucat',tangan=.265,anyam=False)
a=np.linspace(0,2*np.pi,37)[:-1]      # petak hitam di bibir
for t in a: p=np.array([[(.40-.0225)*np.sin(t+x*.042)*(1+y*.030),(.40-.0225)*np.cos(t+x*.042)*(1+y*.030),-.085-.0008] for x,y in((-1,-1),(1,-1),(1,1),(-1,1))]); V=p; S.tambah('perisai__kotak_hitam',(V,np.tile([0,0,1.],(4,1)),np.array([[0,2,1],[0,3,2]]) if np.cross(V[2]-V[0],V[1]-V[0])[2]>0 else np.array([[0,1,2],[0,2,3]])))
q=Kaku(); tombak_lengkap(q,-.95,.75,.22,.0095,'lembing',besi='besi',kayu='kayu_tombak'); Rl=sumbu([0,0,1.],0.); [S.tambah(n_.replace('tombak__','lembing__'),putar(m,Rl,np.array([HZ[0]+.0,0,HZ[2]-.018]))) for n_,m in q.hasil().items()]
e=np.linspace(0,1,80); S.pipa('lembing__tali_kulit',np.stack([HZ[0]+.0105*np.cos(e*2*np.pi*7),-.14+.07*e,HZ[2]-.018+.0105*np.sin(e*2*np.pi*7)],1),.0018,ns=5)
Z.selesai(['tunik','betis','zirah','helm','tombak','lembing','perisai'],'helm',kanan=dict(K=T,grup='tombak',nama='tombak',r=.0115,titik=(-.40,-.52,.225),lantai=-1.10),perisai=dict(K=S,dalam=dl,belakang=bl,HZ=HZ,r=.0082,hadap=65))
