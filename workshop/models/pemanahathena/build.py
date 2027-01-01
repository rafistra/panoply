# Pemanah Athena berpakaian Skythia sekitar 510 SM menurut piring Epiktetos (British Museum 1837,0609.59)
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/greek/kit.py').read(),'greek/kit.py','exec'))
Z=Zirah('pemanahathena'); K=Z.K
AS='assets/site/armours/pemanahathena/'; r_=np.random.default_rng(2)
im=kanvas(768,768,'#b98d44')      # motif lonjong kosong miring dan titik
for i in range(8):
    for j in range(8):
        x,y=(i+.5*(j%2)+.25)/8,(j+.5)/8; q=np.linspace(0,2*np.pi,17); [garis(im,[(x+dx+.030*np.cos(a)*.75-.012*np.sin(a)*.65,y+.030*np.cos(a)*.65+.012*np.sin(a)*.75) for a in q],'#5a3320',5) for dx in(-1,0,1)]; [bulat(im,(x+.0625+dx,y),.006,'#8a3a26') for dx in(-1,0)]
simpan_cat(im,AS+'pattern.jpg',aus=.1); meander(AS+'meander.jpg',dasar='#2f4370',garis_='#d8c48c',n=8)
Z.bahan('besi','besi_tempa','perunggu','linen','kulit_sabuk','tali_kulit','sol','tali_busur','bulu_panah','kayu_panah','tanduk','urat','tepi_sepatu','rambut_kepala',pola_=dict(POLA['wol_halus']('#b98d44')),jalur='pita #2f4370',tepi_cokelat='pita #5a3320',lipit=dict(jenis='ubin',peta='pattern.jpg'),kempa='wol #a07a50',kulit_wadah='kulit #6d4426',sisik_='kulit #94683a',tali_merah='pita #7a2a22',cat_motif='polos #5a3320',cat_bata='polos #8a3a26')
Z.celana('celana','lipit',bawah=-1.535,prof=((-.72,.0025),(-.95,.0028),(-1.10,.0026),(-1.20,.0014),(-1.55,.0012)))
Z.baju('jaket','lipit',hem=-.800,leher=-.110,lengan=ALL-.006,longgar=.0015,lengan_prof=[(0,.002),(.25,.003),(ALL,.001)],kibar=.016,lipat=.012,nl=16,ikat=-.60,tepi='jalur',tepi_w=.008,tepi_di=('leher','lengan','hem'))
Z.motif_kain('jaket__lipit',.27); Z.motif_kain('celana__lipit',.27)
for sg in(1,-1):
    T_,L_=Z.tungkai(-.86,-1.515,.0006); K2=Kaku(); K_0=K; 
    F=lambda a,b,T_=T_:T_(np.asarray(a)/.060,np.asarray(b)*1.)
    K=K2; x=np.linspace(.0,L_-.004,60); K2.isi('celana__jalur',[Sj.pita(T_(W(90)+0*x,x)+u_(T_.luar(T_(W(90)+0*x,x)))*.0006,np.repeat([[0,0,1.]],60,0),.0012,.0085)]); [K2.pipa('celana__tepi_cokelat',T_(np.linspace(0,2*np.pi,33)[:-1],0*np.arange(32)+y),.0016,True,ns=5) for y in(L_-.004,L_-.012)]; K=K_0
    for n_,m in K2.hasil().items(): K.tambah(n_,m if sg>0 else cermin([m])[0])
for sg in(1,-1): Z.tali_miring('jaket','jalur',[-sg*.045,-.178,-.015],[sg*.115,-.560,Z.CZ+.07],w=.0085,teb=.0014,off=.0010,arah=1,kendur=.002) if sg>0 else Z.tali_miring('jaket','jalur',[.045,-.178,-.015],[-.030,-.430,Z.CZ+.10],w=.0085,teb=.0014,off=.0006,arah=1,kendur=.002)
Z.sabuk('sabuk','kulit_sabuk',y=-.605,w=.0140,ujung=.10)
Z.rambut(janggut=False,nm='rambut',garis=((0,.040),(.55,.038),(.95,.020),(1.25,-.030),(1.50,-.010),(1.75,-.050),(2.10,-.095),(3.15,-.108)),tebal=.0050)
H=HelmFrigia(Z,yp=.150,kap=6.0,AX=.1010,AF=.1190,AB=.1260,Yb=.046,Yt=.282,pang=2.1,profil=[(0,1),(.16,1.0),(.32,.93),(.48,.80),(.64,.64),(.80,.50),(.92,.35),(.975,.20),(1,.03)]); H.kubah('kempa',gulung=0)
H.dinding_garis('kempa',[(180,.235),(168,.236),(152,.215),(142,.170),(132,.130),(120,.118),(108,.150),(98,.215),(90,.268),(84,.285),(78,.268),(70,.215),(62,.150),(57,.095),(53,.050),(46,.018),(36,.004),(14,.0),(0,0.)],lu=lambda t,d:.016*np.clip((d-.10)/.06,0,1)*ss((q_(t)-112)/26)-.012*np.sin(np.clip(d/.11,0,1)*np.pi)*ss((q_(t)-62)/40)+.030*np.clip((d-.13)/.08,0,1)*(1-ss((q_(t)-112)/26)),rr=.0022)
g_h,Fd=H.Gd
for sg in(1,-1): rel_spiral(K,H.tahap('hias',36,[0,-.02,.06])+'__jalur',Fd,.168,-.020,R=.017,putar_=1.7,sisi=sg,w0=.0024,w1=.0016)
KB=Kaku(); w0=.072; pts=[(-w0,0),(w0,0),(w0*.97,.18),(w0*.80,.40),(w0*.52,.57),(.018,.635),(-.018,.635),(-w0*.50,.57),(-w0*.80,.40),(-w0*.97,.18)]; kotak_pipih(KB,'panah',pts,.022,bahan='kulit_wadah',pinggir='tepi_sepatu')
for j in range(13):
    for sg in(1,-1):
        y=.045+j*.040; lb=np.interp(y,[0,.18,.40,.57],[w0,w0*.97,w0*.80,w0*.52]); n=3
        for i in range(n): x=-lb*.80+(i+.5*(j%2)+.3)*lb*.95/n; q=np.linspace(0,np.pi,9); KB.pipa('panah__sisik_',np.stack([x+.0085*np.cos(q),y+.012*np.sin(q),0*q+sg*.0215],1),.0016,ns=4)
for i in range(5): panah_lepas(KB,'panah',[-.045+.022*i,-.085-.008*(i%2),(i%3-1)*.007],L=.20,arah=(0,-1.,0))
e=np.linspace(0,1,30)
for sg in(1,-1): KB.lembar('panah__kulit_wadah',lambda a,b,sg=sg:(lambda a,b:np.stack([-.052+.030*a*(1-.1*b)+.05*b,.004+.19*b,sg*(.0245+.006*np.sin(b*3))],-1))(*np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float))),np.linspace(-1,1,7),np.linspace(0,1,15),0.,.0016,lambda Q,sg=sg:0*Q+[0,0,sg*1.]) if sg>0 else None
Z.telamon(KB,[(-w0-.004,.060,0),(-w0*.95-.006,.300,0)],bahan='tali_merah',w=.0070,pit=(20,28,36),yaw=(-8,-2,4),zz=(.06,.10,.14))
B=Kaku(); busur(B,T=.40,lekuk=.120,kuk=.100,siah=.060,w=.0140)
T=Kaku(); q=Kaku(); panah_lepas(q,'anak',[0,.14,0],L=.60,arah=(0,1.,0)); [T.tambah(n_,m) for n_,m in q.hasil().items()]; T.bola('anak__perunggu',[0,.14-.60-.012,0],.0060,(.75,2.6,.45),2)
Z.ikut=dict(rambut='jaket')
Z.selesai(['celana','jaket','sabuk','helm','panah','anak','busur'],'panah',kanan=dict(K=T,grup='anak',nama='anak panah',r=.0045,titik=(-.40,-.56,.22)),kiri=dict(K=B,grup='busur',nama='busur',r=.0130,titik=(.40,-.58,.24),poros=(.05,1,.16),mata=(1,0,-.25)))
