# Prajurit istana Pylos sekitar 1250 SM menurut fresko pertempuran Balai 64: helm gading, kilt hitam putih, satu pelindung betis
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/greek/kit.py').read(),'greek/kit.py','exec'))
Z=Zirah('pylos'); K=Z.K
AS='assets/site/armours/pylos/'; simpan_gigi(AS+'zigzag.jpg',n=8)
Z.bahan('besi','perunggu','perunggu_terang','emas','linen','kulit_sabuk','tali_kulit','kulit_sarung','sol','kayu_tombak','gading','tepi_sepatu','bulu_kuda','papan','tali_pegangan','rambut_kepala',gading_babi='polos #e9dfc6',kulit_topi='kulit #33261f',hitam='wol_halus #2b2624',hitam_kulit='kulit #2c2422',lilit_putih='linen #e6dec9',pita_gelap='pita #4a2f2a',kayu_hitam='polos #33261f',gigi_=dict(jenis='ubin',peta='zigzag.jpg'),sarung_putih='kulit #cfc3a6')
Z.sandal(naik=.030,silang=1)
Z.baju('tunik','linen',hem=-.655,leher=-.135,lengan=.12,longgar=.002,kibar=.006,lipat=.004,ikat=-.60,cekik=.006)
rok(Z,'rok','hitam',hem=-.950,kibar=.046,lipat=.008,nl=8); Z.pita_badan('rok','gigi_',-.948,-.850,off=.0016,teb=.0012,uv=3.,nv=13); Z.sabuk('rok','hitam_kulit',y=-.604,w=.0120,ujung=0)
pembalut(Z,'lilit','lilit_putih',-1.120,-1.530,tali='lilit_putih',putaran_=9,w=.0140,gelang=((.030,'pita_gelap',.0070),(.085,'pita_gelap',.0035),(.930,'pita_gelap',.0070),(.985,'pita_gelap',.0030)))
K0=Z.K; Z.K=Kaku(); Z.pelindung_kaki('betis','perunggu_terang',y0=-1.165,y1=-1.385,sudut=62,lebih=.0135,relief=lambda q,x:.0026*np.exp(-((np.hypot(q/.72,(x-.11)/.085)-.80)/.07)**2)+.0024*np.exp(-(q/.07)**2)*np.exp(-((x-.11)/.07)**4),tepi=.0018,tali='tali_kulit',n_tali=2,nu=45,nv=45); B_=Z.K.hasil(); Z.K=K0      # hanya di kaki kanan
for n_,m in B_.items(): V=np.asarray(m[0]); F_=np.asarray(m[2]); q,u=potong_(m,V[F_][...,0].mean(1)<0); K.tambah(n_,tuple(q))
H=helm_babi(Z,baris=5,n=24,AX=.1030,AF=.1210,AB=.1240,Yt=.232); nk=H.tahap('puncak',10,[0,.16,0]); p=H.pusat(.002); K.bola(f'{nk}__kulit_topi',p,.0120,(1,.6,1),2)
for sg in(1,-1): e=np.linspace(0,1,13); K.pipa(f'{nk}__gading',p+np.stack([sg*.0055*np.ones(13),.045*np.sin(e*2.2)/np.sin(1.571)*.95,.030*(1-np.cos(e*2.3))],1),np.interp(e,[0,1],[.0062,.0022]),ns=8)
KP=Kaku(); g=pedang_perunggu(KP,.34,[(0,.0190),(.4,.0160),(.8,.0100),(1,.0010)],sarung='sarung_putih',gagang='gading',GP=.044,bahu=.028,r=.0155,ujung=.022)
Z.telamon(KP,g,bahan='hitam_kulit',w=.0150,nm_tali='selempang'); Fb=Z.muka_badan(-1)      # simpul dua pita di belakang bahu kanan
c0=np.array([-.088,-.190]); pb=Fb(np.array([c0[0]]),np.array([c0[1]]),.006)[0]; K.bola('selempang__hitam_kulit',pb,.0125,(1.2,.9,.6),2)
for dx,L_ in((-.030,.17),(.022,.15)): e=np.linspace(0,1,16); X=c0[0]+dx*e+.006*np.sin(e*7); Y=c0[1]-L_*e; P_=Fb(X,Y,.004+.006*np.sin(e*np.pi)); K.isi('selempang__hitam_kulit',[Sj.pita(P_,np.repeat([[1.,.15,0]],16,0),.0018,.0085)])
T=Kaku(); tombak_lengkap(T,-1.10,1.10,.20,.0110,'tombak',besi='perunggu_terang',kayu='kayu_hitam')
Z.selesai(['sepatu','tunik','rok','lilit','betis','selempang','helm','pedang','tombak'],'helm',kanan=dict(K=T,grup='tombak',nama='tombak',r=.0110,titik=(-.40,-.52,.225),lantai=-1.10))
