# Pangeran perang Meroe sekitar tahun 20 menurut relief Arikankharer (Worcester Art Museum 1922.145) dan pahatan Kuil Singa di Naqa
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/africa/kit.py').read(),'africa/kit.py','exec'))
Z=Zirah('meroe'); K=Z.K
Z.bahan('emas','besi','tali_kulit','kulit','kulit_sarung',linen_tunik='linen #ece5d3',tali_linen='katun #d8cba9',selempang='wol_halus #7a2428',rumbai='wol #8d3230',sol='kulit #7b5330',tali_sandal='kulit #5f3a20',kulit_emas='kulit #7a4a26',batu='polos #55575a',rambut_kepala='polos #17120f',batu_merah='polos #8c2f22',kayu_gagang='kayu #5a3a22',kayu_tombak='kayu #7b5836')
Z.baju('tunik','linen_tunik',hem=-1.010,lengan=.205,longgar=.0035,lengan_prof=[(0,.004),(.205,.007)],kibar=.055,lipat=.010,nl=8,leher=-.130,dekolte=.080,ikat=-.580,tepi='tali_linen',tepi_w=.007,tepi_di=('leher','hem','lengan'))
Z.celemek('tunik','linen_tunik',y0=-.600,y1=-.985,t0=-14,lebar=lambda v:.105+.045*v,tebal=.0042,ruang=.0030,lipat=.002,bawah=lambda a:-.008*a,tepi='tali_linen',tepi_w=.006)
Z.sandal('sandal','sol','tali_sandal',tebal=.0095,lebih=.0060,jenis='silang',lebar=.0090,ikat=2)
# selempang pinggang dan dua ujung berumbai
Z.sabuk('selempang','selempang',y=-.580,w=.0480,tebal=.0060,ujung=0,miring=.030); Z.sabuk('selempang','rumbai',y=-.556,w=.0050,tebal=.0076,ujung=0,miring=.030); Z.sabuk('selempang','rumbai',y=-.604,w=.0050,tebal=.0076,ujung=0,miring=.030)
for t0,y1 in((16,-.955),(-24,-.935)): Z.celemek('selempang','selempang',y0=-.600,y1=y1,t0=t0,lebar=lambda v:.030+.006*v,tebal=.0044,ruang=.0070,lipat=.003,tepi='rumbai',tepi_w=.006,rumbai=('rumbai',.045,20))
# pita bersayap di bawah lutut
T_,ke_,_=Z.di_anggota('betis',-1.135,-1.260,.0030); K2=Kaku(); a=np.linspace(-np.pi,np.pi,73); K2.lembar('pita_lutut__kulit_emas',lambda a,v:T_(np.asarray(a),.012+.016*np.asarray(v),.0),a,np.linspace(0,1,3),0.,.0024,lambda Q:T_.luar(Q))
for sg in(1,-1):
    for i in range(9):
        e=np.linspace(0,1,10); a0=sg*(.16+.27*i); x0=.018; L=np.interp(i,[0,4,8],[.036,.062,.030]); c=T_(a0+sg*.34*e,x0+L*e,.0034+.0008*(i%2)); K2.pipa('pita_lutut__emas',c,np.interp(e,[0,.2,.8,1],[.0034,.0054,.0048,.0020]),ns=7)
q=T_(np.array([0.]),np.array([.022]),.0050)[0]; K2.bola('pita_lutut__emas',q,.0110,(1,1,.55),2); Z.pasang_anggota(K2,None)
Z.kalung_manik('kalung','emas',y=-.150,r=.0120,n=1,turun=.052,ruang=.0015)
Z.gelang('gelang','emas','hasta',.165,n=3,r=.0050,jarak=.030); 
T_,ke_,_=Z.di_anggota('hasta',.155,.240,.0012); K2=Kaku(); K2.lembar('gelang__kulit_emas',lambda a,v:T_(np.asarray(a),.008+.064*np.asarray(v),0.),np.linspace(-np.pi,np.pi,49),np.linspace(0,1,9),0.,.0020,lambda Q:T_.luar(Q)); Z.pasang_anggota(K2,'hasta_')
# pedang pendek miring tinggi di dada, gagang kepala binatang, sarung beranyam silang
c,N_=Z.tali_sudut('pedang_dada','tali_kulit',[(-34,-.150),(-24,-.215),(-8,-.285),(14,-.360)],w=.0120,teb=.0026,off=.0012); Z.tali_sudut('pedang_dada','tali_kulit',[(-34,-.150),(-120,-.135),(-180,-.190),(122,-.300),(66,-.405),(34,-.425)],w=.0120,teb=.0026,off=.0012)
c,N_=Z.tali_sudut('pedang_dada','kulit_sarung',[(-6,-.318),(10,-.360),(27,-.404),(43,-.450)],w=.046,teb=.0120,off=.0040); tg=u_(np.gradient(c,axis=0)); sb=np.cross(tg,N_); m=len(c)
for s in(1,-1):
    for j in range(9): e=np.linspace(0,1,6); i0=j*(m-1)/9; idx=np.clip((i0+e*(m-1)/9*1.).astype(int),0,m-1); K.pipa('pedang_dada__emas',c[idx]+sb[idx]*(s*(e-.5)*.040)[:,None]+N_[idx]*.0066,.0011,ns=5)
    K.pipa('pedang_dada__emas',c+sb*s*.0225+N_*.0052,.0019,ns=6)
K.pipa('pedang_dada__emas',np.stack([c[-1]+sb[-1]*.022,c[-1]+tg[-1]*.034,c[-1]-sb[-1]*.022]),.0040,ns=7); K.bola('pedang_dada__emas',c[-1]+tg[-1]*.040,.0078,(1,1,1),2); p0,t0,n0,s0=c[0]+N_[0]*.002,-tg[0],N_[0],sb[0]
K.pipa('pedang_dada__kayu_gagang',p0+t0*np.array([[-.004],[.010],[.040],[.066]])+n0*np.array([[0],[.001],[.002],[.003]]),np.array([.0150,.0120,.0100,.0110]),ns=10); h_=p0+t0*.082+n0*.005; K.bola('pedang_dada__emas',h_,.0155,(1.,1.,1.),2); K.bola('pedang_dada__emas',h_+t0*.014+n0*.006,.0090,(1,1,1),2); [K.bola('pedang_dada__emas',h_+s0*q*.012-t0*.006+n0*.006,.0052,(1,1,1),1) for q in(1,-1)]
# cincin pemanah batu di ibu jari tidak dipasang di manekin polos; rambut pendek rapat dan mahkota pita
Z.rambut_keriting(tebal=.0085,tinggi=.002,ikal=.0026,n=14000); F=Z.ikat_kepala('kulit_emas',y=.058,w=.0160,teb=.0026,condong=.010,ny=7,nm='mahkota',urut=9); KL=Z.permukaan_kepala(); a=np.linspace(0,2*np.pi,121)[:-1]
for v in(-.92,-.35,.92): K.pipa('kabuto_mahkota__emas',F(a,v,.0030),.0019,True,ns=6)
for i,x in enumerate(np.linspace(.20,2*np.pi-.20,27)):      # deretan kobra kecil
    p=F(x,.9,.0034); n=u_(np.array([np.sin(x),0,np.cos(x)])); K.pipa('kabuto_mahkota__emas',np.array([p+[0,-.016,0]+n*.001,p+[0,-.004,0]+n*.0030,p+[0,.008,0]+n*.0016,p+[0,.015,0]+n*.0046]),np.array([.0020,.0044,.0040,.0024]),ns=7); K.bola('kabuto_mahkota__emas',p+[0,.0215,0]+n*.0030,.0044,(1,1,.6),1); q=F(x+.11,-.66,.0030); K.bola('kabuto_mahkota__batu_merah',q,.0032,(1,1,.7),1)
p=F(0.,.1,.0030); K.bola('kabuto_mahkota__emas',p+[0,.004,.010],.0140,(.85,.9,1.1),2); K.bola('kabuto_mahkota__emas',p+[0,-.004,.024],.0088,(.8,.8,1.2),2); e=np.linspace(0,1,16)
for sg in(1,-1): r=.0125*(1-.45*e); K.pipa('kabuto_mahkota__emas',p+np.stack([sg*(.010+.006*e),.008+r*np.sin(1.2+e*5.2),.008-r*np.cos(1.2+e*5.2)],1),.0036*(1-.55*e),ns=7)
K.pipa('kabuto_mahkota__emas',p+np.array([[0,.014,.008],[0,.026,.010]]),.0042,ns=7); K.bola('kabuto_mahkota__emas',p+[0,.046,.011],.0210,(1,1,.28),3); K.bola('kabuto_mahkota__batu_merah',p+[0,.046,.0155],.0135,(1,1,.25),2)
# kapak perang bermata bulan sabit di tangan kanan, tombak di tangan kiri
T=Kaku(); tongkat(T,'kapak',-.200,.560,.0125,.0120,bahan='kayu_gagang'); T.bola('kapak__kayu_gagang',[0,-.204,0],.0195,(1,.8,1),2); T.bola('kapak__kayu_gagang',[0,.562,0],.0140,(1,.9,1),2); Pt=[(.010,.450),(.040,.440),(.078,.418),(.098,.408),(.108,.440),(.112,.480),(.106,.520),(.094,.556),(.076,.540),(.040,.508),(.010,.500)]; keping(T,'kapak__besi',Pt,-.0028,.0028,lambda q:q,.0022); T.pipa('kapak__tali_kulit',np.stack([.0135*np.sin(np.linspace(0,40,120)),np.linspace(.440,.512,120),.0135*np.cos(np.linspace(0,40,120))],1),.0018,ns=5)
B=Kaku(); tongkat(B,'tombak',-1.110,.560,.0115,.0105,bahan='kayu_tombak'); e=np.linspace(0,1,26); w=np.interp(e,[0,.10,.22,.36,.60,.82,1],[.0240,.0215,.0200,.0270,.0300,.0200,.0006]); y=.625+.300*e; keping(B,'tombak__besi',[(a,b) for a,b in zip(w,y)]+[(-a,b) for a,b in zip(w[::-1],y[::-1])],-.0022,.0022,lambda q:q,.0016); B.pipa('tombak__besi',np.array([[0,.63,0],[0,.90,0]]),np.array([.0050,.0010]),ns=8); B.loft('tombak__besi',[.545,.548,.600,.628,.632],0.,[.0120,.0135,.0110,.0140,.0100],[.0120,.0135,.0110,.0100,.0060],nj=14)
for i in range(22): a_=i*2*np.pi/22; d=np.array([np.cos(a_),0,np.sin(a_)*.55]); B.pipa('tombak__emas',np.array([[0,.420,0]+d*.0120,[0,.470,0]+d*.020,[0,.530,0]+d*.046]),np.array([.0022,.0034,.0046]),ns=6)
B.loft('tombak__emas',[.405,.408,.424,.428],0.,[.0125,.0150,.0150,.0125],[.0125,.0150,.0150,.0125],nj=14)
Z.ikut=dict(rambut='helm')
Z.selesai(['tunik','sandal','selempang','pita_lutut','kalung','gelang','pedang_dada','helm','kapak','tombak'],'helm',kanan=dict(K=T,grup='kapak',nama='kapak',r=.0128,titik=(-.37,-.55,.24),poros=(-.10,1,.42)),kiri=dict(K=B,grup='tombak',nama='tombak',r=.0118,titik=(.42,-.52,.22),poros=(0,1,0)))
