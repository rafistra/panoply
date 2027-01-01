# Aristion sekitar 510 SM menurut nisannya di Athena (NAM 29) dan rekonstruksi warnanya; tombak di tangan kiri, kaki telanjang
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/greek/kit.py').read(),'greek/kit.py','exec'))
Z=Zirah('aristion'); K=Z.K
AS='assets/site/armours/aristion/'; meander(AS+'meander.jpg',dasar='#c9a24a',garis_='#2b5a5c',n=8); meander(AS+'meander_red.jpg',dasar='#a83a2c',garis_='#2b6a62',n=8)
im=kanvas(256,128,'#e9e2d0')
for i in range(16):
    for j in range(8): bulat(im,((i+.5*(j%2)+.25)/16,(j+.5)/8),.0045,'#5a86a0')
simpan_cat(im,AS+'dots.jpg',aus=.1)
Z.bahan('besi','besi_tempa','perunggu','perunggu_terang','linen','linen_putih','kulit_sabuk','tali_kulit','kulit_sarung','sol','kayu_tombak','gading','kulit_perisai','tali_pegangan','tepi_sepatu','bulu_kuda','rambut_kepala','gagang',khiton='linen #ebe4d3',kuning='linen #c9a24a',biru='pita #2f4f86',biru_cat='logam #2f4b80',hijau='pita #2f7468',merah='pita #a83a2c',merah_='polos #a83a2c',bulu_merah='polos #8c2d24',bulu_biru='polos #27365e',emas_cat='polos #d2aa45',meander_=dict(jenis='ubin',peta='meander.jpg'),meander_merah=dict(jenis='ubin',peta='meander_red.jpg'))
Z.baju('tunik','khiton',hem=-.905,leher=-.135,lengan=.20,longgar=.004,lengan_prof=[(0,.005),(.20,.014)],kibar=.044,lipat=.030,nl=14,tepi='hijau',tepi_w=.008,tepi_di=('hem','lengan'),ikat=-.60,hem_prof=lambda a:.018*np.cos(2*a))
betis_hoplit(Z,bahan='biru_cat',tepi='emas_cat',y0=-1.040,y1=-1.515,lutut=.040)
linotoraks(Z,bahan='kuning',tepi='biru',panjang=.165,n=14,ikat='merah',cincin='biru',lebar=.046,x=.090,rumbai='khiton',pusat=(0.,-.470),kembang=.004)
Z.pita_badan('zirah','meander_merah',-.440,-.400,off=.0006,teb=.0010,uv=3.5); Z.pita_badan('zirah','hijau',-.603,-.585,off=.0008,teb=.0010); a=np.linspace(-np.pi,np.pi,241); Fz=Z.pita_badan('zirah','biru',-.586,-.5835,off=.0010,teb=.0012); K.pipa('zirah__merah_',Fz(a/np.pi,4+4.5*((np.arange(241)%4<2)*1.-.5)*-1-4)+u_(Fz(a/np.pi,0*a)*[1,0,1]-[0,0,Z.CZ])*.0014,.0016,ns=4)
for sg,F in Z.EP.items():
    for k in range(12): t=k*np.pi/6; K.pipa('zirah__biru',F(np.array([.16*np.cos(t),.52*np.cos(t)]),np.array([.36+.020*np.sin(t),.36+.066*np.sin(t)]),.0054),np.array([.0030,.0007]),ns=4)
    p=F(0.,.36,.0050); n_=u_(F(0.,.36,.01)-F(0.,.36,0.)); paku(K,'zirah__merah_',p[None],n_[None],.0068,.0025)
    U=np.linspace(-.62,.62,7); V=np.linspace(.022,.115,7); K.lembar('zirah__merah_',lambda u,v,F=F:F(u,v,.0046),U,V,0.,.0009,lambda Q:0*Q+[0,.2,1.]); p=F(0.,.066,.0060); n_=u_(F(0.,.066,.01)-F(0.,.066,0.)); K.bola('zirah__hijau',p,.0150,(1.15,1.15,.35),2); K.bola('zirah__emas_cat',p+n_*.0036,.0100,(.95,1.1,.55),2); K.bola('zirah__emas_cat',p+n_*.0075+[0,-.005,0],.0048,(1.1,.8,.7),2)
z=Z._titik_dada(0.,-.470); K.bola('zirah__biru',z+[0,0,.002],.0100,(1.,1.,.5),2)
H=Helm(Z,AX=.1000,AF=.1200,AB=.1240,Yb=.046,Yt=.176,pang=2.1,profil=[(0,1),(.20,.985),(.42,.905),(.62,.77),(.80,.56),(.92,.34),(1,.03)]); H.kubah('biru_cat',gulung=0)
H.dinding_garis('biru_cat',[(180,.110),(150,.106),(130,.092),(116,.062),(108,.030),(100,.006),(92,-.000),(70,-.0005),(40,-.0005),(14,-.0005),(0,-.0005)],lu=lambda t,d:.010*np.clip((d-.08)/.03,0,1)**2-.010*np.sin(np.clip(d/.10,0,1)*np.pi)*np.clip((q_(t)-105)/30,0,1)); H.pita_datar('emas_cat',0.,.045,teb=.0010)
for sg in(1,-1):
    p0=(W(72)*sg,.20); nmh=H.tahap('hias',15,[0,.02,.10]); paku(K,f'{nmh}__merah_',H(p0[0],p0[1],.0006)[None],H.n(p0[0],p0[1])[None],.0060,.0030); t=np.arange(8)*np.pi/4; P_=np.array([H(p0[0]+.0115*np.cos(a)/.1,p0[1]+.0115*np.sin(a)/H.LP,.0006) for a in t]); paku(K,f'{nmh}__khiton',P_,np.repeat(H.n(p0[0],p0[1])[None],8,0),.0044,.0022)
H.jambul_sikat('bulu_biru',tinggi=.050,warna2='bulu_merah',ekor=.30)
Z.rambut(janggut=True,garis=((0,.050),(.55,.048),(.95,.030),(1.25,-.018),(1.50,.000),(1.75,-.050),(2.10,-.115),(3.15,-.128)),tebal=.0095)
for i in range(13): a=W(-54+9*i); c_=H(a,0.,0.)*[1,0,1]+[0,.040,0]; c_=c_*[.985,1,.985]; q=np.linspace(0,1,15); K.pipa('janggut__rambut_kepala',c_+np.stack([.0045*np.cos(q*9)*np.cos(a),-.004+.0045*np.sin(q*9),.0045*np.cos(q*9)*-np.sin(a)],1)*(1-q[:,None]*.7),.0026,ns=5)
T=Kaku(); q=Kaku(); tombak_lengkap(q,-1.10,1.02,.26,.0125,'tombak',besi='besi',kayu='kayu_tombak'); [T.tambah(n_,m) for n_,m in q.hasil().items()]
Z.ikut=dict(janggut='tunik')
Z.selesai(['tunik','betis','zirah','helm','tombak'],'helm',kiri=dict(K=T,grup='tombak',nama='tombak',r=.0125,titik=(.40,-.50,.225),lantai=-1.10))
