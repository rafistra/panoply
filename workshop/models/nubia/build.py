# Pemanah Nubia dalam pasukan Mesir sekitar 2000 SM menurut model kayu makam Mesehti (Kairo CG 257)
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/africa/kit.py').read(),'africa/kit.py','exec'))
Z=Zirah('nubia'); K=Z.K
Z.bahan('kulit','tali_kulit',kulit_merah='kulit #83331f',kulit_putih='linen #e2d8c0',kulit_gelap='kulit #2c201b',linen_hijau='katun #3d7a63',manik_hijau='polos #3f9a8c',rambut_kepala='polos #1c1613',kain_putih='linen #ece5d2',kayu_busur='kayu #7c3f22',ujung_hitam='kayu #1d1815',tali_busur='polos #cdbb94',kayu_panah='kayu #b0894f',batu_api='polos #6d6459')
Z.kain_lilit('rok','kulit_merah',atas=-.630,hem=-.862,kibar=.006,lipat=.002,tebal=.0060,longgar=.0026,tepi='kulit_putih',tepi_w=.007,tepi_di=('hem',),hem_prof=lambda a:.030*np.exp(-(a/.42)**2))
Z.sabuk('ikat','kulit_putih',y=-.634,w=.0155,tebal=.0026,ujung=0)
TS=TabungBadan(np.minimum(Z.B,.2),Z.lo,Z.h,Z.CZ,-.67,-.60,.0006,None,None); a=np.linspace(0,2*np.pi,73)[:-1]
for b,y in(('linen_hijau',-.6225),('kulit_gelap',-.6455)): r=TS.r(a,0*a+y)-.0004; K.pipa(f'ikat__{b}',np.stack([r*np.sin(a),0*a+y,TS.CZ+r*np.cos(a)],1),.0020,True,ns=6)
a=np.linspace(0,2*np.pi,71)[:-1]; r=TS.r(a,0*a-.634)+.0006; [K.bola('ikat__linen_hijau' if i%2 else 'ikat__kulit_merah',[r[i]*np.sin(a[i]),-.634,TS.CZ+r[i]*np.cos(a[i])],.0042,(1,1,1),1) for i in range(len(a))]
Z.celemek('juluran','kulit_merah',y0=-.650,y1=-1.125,lebar=lambda v:.026+.020*v,tebal=.0030,ruang=.0022,lipat=.0012,tepi='kulit_putih',tepi_w=.006); FJ=Z.FC
for i,v in enumerate(np.linspace(.16,.88,5)):      # lima belah ketupat tempelan bertepi gelap
    e=np.array([[0,-1],[1,0],[0,1],[-1,0]],float); H_=.475; s_=.0165+.0035*v
    for b,k,o in(('kulit_gelap',1.24,.0030),('kulit_putih',1.,.0038)):
        q=np.array([FJ(x*s_*k*.80/(.026+.020*v),v+y*s_*k*1.25/H_,o) for x,y in e]); c=FJ(0.,v,o); n_=u_(np.cross(q[1]-q[3],q[0]-q[2])); n_=n_*np.sign(n_[2]); P5=np.vstack([c[None],q]); f=np.array([[0,1,2],[0,2,3],[0,3,4],[0,4,1]]); w=np.cross(P5[1]-P5[0],P5[2]-P5[0])@n_; K.tambah(f'juluran__{b}',(P5,np.repeat(n_[None],5,0),f if w>0 else f[:,::-1]))
for sg in(1,-1): Z.tali_sudut('ikat','kulit_putih',[(180+sg*2,-.634),(180+sg*7,-.680),(180+sg*9,-.745)],w=.011,teb=.0022,off=.0030)
K.bola('ikat__kulit_putih',np.array([0,-.634,TS.CZ-TS.r(np.array([np.pi]),np.array([-.634]))[0]-.006]),.0120,(1.25,.9,.7),2)
Z.kalung_manik('kalung','manik_hijau',y=-.128,r=.0027,turun=.016)
Z.gelang('gelang','manik_hijau','betis',-1.525,n=1,r=.0027,manik=True); Z.gelang('gelang','manik_hijau','hasta',.205,n=1,r=.0027,manik=True); Z.gelang('gelang','kulit_putih','lengan',.17,n=1,r=.0030,pang=(.55,3.2),sisi='kanan')
H=Helm(Z,AX=.0930,AF=.1030,AB=.1200,Yb=.046,Yt=.158,pang=2.2,profil=[(0,1.),(.2,1.0),(.42,.95),(.62,.82),(.80,.60),(.92,.35),(1,.03)],rim=lambda t:.016*np.exp(-(t/.9)**2),relief=lambda t,f:.0017*np.abs(np.sin(t*24))*np.clip((1-f)*3,0,1))
H.kubah('rambut_kepala',teb=.0050,nu=181,nv=33,nm='rambut_atas',gulung=0,lapis='rambut_kepala')
rambut_sisi(H,'rambut_kepala',lambda t:.158+0*t,lambda t,v:.036*v**1.2*np.abs(np.sin(t))**.6+.008*v,t0=50.,alur=48,dalam=.0019,teb=.016)
H.pita_datar('kain_putih',f0=.19,f1=.33,teb=.0014,nm='pita',o=.0012); pb=H(np.pi,.25,.006); K.bola('kabuto_pita__kain_putih',pb,.0105,(1.3,.9,.6),2)
for sg in(1,-1): x=np.linspace(0,1,12); p=np.stack([sg*(.006+.020*x+.004*np.sin(x*5)),pb[1]-.088*x,pb[2]-.0035-.018*np.sin(x*1.6)],1); K.isi('kabuto_pita__kain_putih',[Sj.pita(p,np.repeat([[1.,0,0]],12,0),.0016,.014)])
e=np.linspace(0,2*np.pi,25)[:-1]; K.pipa('kabuto_pita__kain_putih',np.stack([.019*np.sin(e),pb[1]+.018+.016*np.cos(e),pb[2]-.004+0*e],1),.0042,True,ns=6)
B=Kaku(); s_=np.linspace(-1,1,61); T_=.61; zb=.050*(1-s_**2)+.030*np.clip((np.abs(s_)-.90)/.10,0,1)**1.3-.050; zb=zb-np.interp(-.10,s_*T_,zb); p=np.stack([0*s_,s_*T_+.10,zb],1); w=np.interp(np.abs(s_),[0,.5,.9,1],[.0125,.0110,.0070,.0045]); t=np.abs(s_)<=.905
batang_busur(B,'busur__kayu_busur',p[t],w[t],w[t]*.95)
for q in(s_>=.90,s_<=-.90): batang_busur(B,'busur__ujung_hitam',p[q],w[q]+.0006,w[q]+.0004)
B.pipa('busur__tali_busur',np.array([p[1]+[0,.004,-.004],(p[1]+p[-2])/2,p[-2]+[0,-.004,-.004]]),.0011,ns=5)
A=Kaku()
for i,(x,z) in enumerate(((.0052,.0),(-.0048,.0030),(.0006,-.0056),(.0004,.0078))):
    x1,z1=x*(1+1.6),z*(1+1.6); A.pipa('panah__kayu_panah',np.array([[x*1.3,.30,z*1.3],[x,0,z],[x1,-.40,z1]]),.0040,ns=7); A.pipa('panah__tali_busur',np.array([[x1*.97,-.385,z1*.97],[x1,-.402,z1]]),.0047,ns=7); A.loft('panah__batu_api',[-.422,-.420,-.404,-.394],x1,[.0070,.0072,.0038,.0012],[.0008,.0013,.0018,.0010],nj=8,z=z1)
Z.ikut=dict(ikat='rok')
Z.selesai(['rok','juluran','kalung','gelang','helm','busur','panah'],'helm',kanan=dict(K=A,grup='panah',nama='panah',r=.0125,titik=(-.33,-.60,.20),poros=(.28,1,.55)),kiri=dict(K=B,grup='busur',nama='busur',r=.0128,titik=(.40,-.52,.24),poros=(.05,1,.10)))
