# Pejuang Khevsur sekitar 1900 menurut REM 12987 dan foto lama: talavari, rantai, chachkani, perisai pari
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/eastern/kit.py').read(),'eastern/kit.py','exec'))
Z=Zirah('khevsur'); K=Z.K
Z.bahan('rantai','rantai_gelap','baja','besi','besi_gelap','besi_tempa','perak','linen','sol','tali_kulit','kulit_sepatu','kulit_sabuk','tepi_sepatu','papan','tali_pegangan','gagang','kulit','kayu','rambut_kepala',talavari='wol #262c42',celana_='wol #262c42',merah='wol_halus #9a2a28',kuning='polos #d2a640',putih='polos #e4ddcb',tali_terang='kulit #b79a68',kulit_perisai='kulit #2c211c',kulit_sarung='kulit #2b201c',tepi_perisai='kulit #241c19')
Z.celana('celana','celana_',bawah=-1.545,prof=((-.72,.010),(-.95,.016),(-1.10,.013),(-1.22,.008),(-1.50,.004),(-1.55,.0012)))
Z.selubung_kaki('kaki','rantai',-1.120,bawah=-1.535,tebal=.0048,naik=.0078,n=14000)
Z.sepatu('sepatu','kulit_sepatu',tinggi=.050,tepi='tepi_sepatu')
Z.baju('talavari','talavari',hem=-.990,lengan=ALL-.006,tebal=.0070,longgar=.003,lengan_prof=[(0,.004),(.25,.006),(.42,.004),(ALL,.002)],kibar=.038,lipat=.014,leher=-.102,ikat=-.590,tepi='merah',tepi_w=.014,tepi_di=('hem','lengan'),belah=[('samping',-.80)])
U=np.minimum(Z.B,.2)
def di_dada(x,y,o=0.): x,y=np.broadcast_arrays(np.asarray(x,float),np.asarray(y,float)); d=np.zeros(x.shape+(3,)); d[...,2]=1; c=np.stack([x,y,0*x+Z.CZ],-1); R=radius(U,Z.lo,Z.h,c.reshape(-1,3),d.reshape(-1,3),.30).reshape(x.shape); return c+d*(R+o)[...,None]
K.lembar('talavari__merah',lambda a,b:di_dada(np.asarray(a)*.064,-.200+(np.asarray(b)-1)*.055),np.linspace(-1,1,17),np.linspace(-1,1,15),.0002,.0014,lambda Q:0*Q+[0,0,1.])
for cx,cy,r in((0,-.255,.022),(-.045,-.228,.011),(.045,-.228,.011),(-.045,-.285,.011),(.045,-.285,.011)): [K.pipa('talavari__kuning',di_dada(cx+r*np.linspace(-1,1,7)*c_,cy+r*np.linspace(-1,1,7)*s_,.0020),.0016,ns=4) for c_,s_ in((1,0),(0,1))]
e=np.r_[np.linspace(-1,1,13),0*np.linspace(-1,1,9)[1:]+1,np.linspace(1,-1,13)[1:],0*np.linspace(-1,1,9)[1:-1]-1]; f=np.r_[0*np.linspace(-1,1,13)+1,np.linspace(1,-1,9)[1:],0*np.linspace(1,-1,13)[1:]-1,np.linspace(-1,1,9)[1:-1]]; [K.bola('talavari__putih',q,.0036,(1,1,.6),1) for q in di_dada(e*.064,-.255+f*.055,.0010)]
Z.baju('rantai','rantai_gelap',hem=-.905,lengan=ALL-.040,tebal=.0052,longgar=.003,lengan_prof=[(0,.005),(.25,.008),(.42,.006),(ALL,.004)],kibar=.030,lipat=.010,leher=-.118,ikat=-.590,belah=[('samping',-.74)],hem_prof=lambda a:.010*np.sin(a*7)+.007*np.sin(a*12+1),n=28000)
Z.pelindung_lengan('lengan','baja',x0=-.040,sudut=100,siku=.022,tali='tali_kulit',tepi=.0016,dalam='baja',relief=lambda a,x:.0026*np.exp(-(a/.05)**2)+.0010*(np.exp(-((np.abs(a)-.22)/.03)**2)))
for sg in(1,-1): Z.tali_badan('tali','tali_terang',[[sg*.100,-.165,-.03],[sg*.050,-.270,.13],[-sg*.065,-.440,.15],[-sg*.165,-.585,.03],[-sg*.120,-.590,-.11],[sg*.040,-.420,-.16],[sg*.110,-.240,-.12],[sg*.100,-.165,-.03]],w=.0140,teb=.0030,off=.0012+.0034*(sg<0),n=110)
Z.sabuk('sabuk','kulit_sabuk',y=-.594,w=.0170,logam='perak',keping=16,ujung=.12)
for t_ in(-34,-50,36): p=Z.Sb(W(t_),-1.6,.014); n_=u_(p*[1,0,1]-[0,0,Z.CZ]); R_=np.stack([np.cross([0,1.,0],n_),[0,1.,0],n_],1); q=Kaku(); q.loft('sabuk__kulit',np.linspace(-.034,.030,6),0.,[.020,.0235,.024,.024,.0235,.022],[.008,.0115,.012,.012,.0115,.010],nj=18,pang=4.); q.bola('sabuk__perak',[0,-.006,.0125],.0055,(1,1,.6),1); [K.tambah(n,(np.asarray(m[0])@R_.T+p,np.asarray(m[1])@R_.T)+tuple(m[2:])) for n,m in q.hasil().items()]
Z.rambut(janggut=True)
H=Helm(Z,AX=.0720,AF=.0800,AB=.0820,CZ=-.010,Yb=.104,Yt=.136,profil=[(0,1),(.22,.96),(.48,.83),(.72,.60),(.90,.33),(1,.03)])
H.kubah('baja',lapis='merah'); a=np.arange(30)*np.pi/15; [K.bola('kabuto_kubah__besi_gelap',H(x,.10,.0014),.0016,(1,1,1),0) for x in a]; H.tirai('rantai',rb=.172,mk=.04,buka=36,cincin='besi_tempa',n=17000)
LB=.72; lb=[(0,.0180),(.6,.0172),(.90,.0150),(.97,.0080),(1,.0005)]
KP=Kaku(); g=sarung_pedang(KP,LB,lb,RC=6.0,logam='perak',gelang=(.06,.20,.34,.48),nm='sarung',gelang_h=.016); Z.gantung(KP,g,sisi=1,logam='perak')
T=Kaku(); pedang_tangan(T,'khmali',LB,lb,logam='baja',hias='perak',RC=6.0,palang=.050,GP=.050,bong=None); [T.bola('khmali__perak',[sg*.052,.054,0],.0075,(1,1,1),2) for sg in(1,-1)]; lidah(T,'khmali__perak',[[0,.054,.0078],[0,.054,-.0078]],[[0,0,1.],[0,0,-1.]],[[0,1.,0]],.020,.012,.0030); e=np.linspace(0,1,9); T.pipa('khmali__perak',np.stack([.022*e**1.6,-.046-.040*e+.010*e**3,0*e],1),np.interp(e,[0,.5,.8,1],[.0120,.0145,.0135,.0050]),ns=10)
S=Kaku(); RP=.150; cb=.018; dl,bl=perisai_lingkar(S,RP,cb,TK=.008,muka='kulit_perisai',dalam='papan',umbo=None,tepi='tepi_perisai',rt=.0040); zf=lambda r:-cb*(np.asarray(r)/RP)**2; RB=np.array([[1.,0,0],[0,0,-1.],[0,1.,0]]).T; e=np.linspace(0,2*np.pi,49)
for r0,r1 in((.128,.149),(.086,.100),(.046,.060)): S.lembar('perisai__besi',lambda a,b,r0=r0,r1=r1:(lambda a,r:np.stack([r*np.sin(a),r*np.cos(a),zf(r)+.0012],-1))(*np.broadcast_arrays(np.asarray(a,float),r0+(r1-r0)*(np.asarray(b,float)+1)/2)),e,np.linspace(-1,1,3),0.,.0018,lambda Q:0*Q+[0,0,1.]); a=np.arange(int(r1*130))*2*np.pi/int(r1*130); rm=(r0+r1)/2; paku(S,'perisai__besi_tempa',np.stack([rm*np.sin(a),rm*np.cos(a),0*a+zf(rm)+.0030],1),[[0,0,1.]],.0036,.0026)
for A_ in(0,np.pi/2): x=np.linspace(-.145,.145,21); S.isi('perisai__besi',[Sj.pita(np.stack([x*np.sin(A_),x*np.cos(A_),zf(np.abs(x))+.0042],1),np.repeat([[np.cos(A_),-np.sin(A_),0]],21,0),.0018,.0075)])
bubut(S,'perisai__besi',[.0160,.0150,.0110,.0060,.0040],[.0004,.008,.018,.0255,.026],30,R=RB)
Z.ikut=dict(janggut='helm')
Z.selesai(['celana','kaki','sepatu','talavari','rantai','lengan','tali','sabuk','helm','sarung','khmali','perisai'],'helm',kanan=dict(K=T,grup='khmali',nama='khmali',r=.0130,titik=(-.36,-.60,.25),poros=(-.20,1.,.42),mata=(0,-.4,1.)),perisai=dict(K=S,dalam=dl,belakang=bl,HZ=[0,0,-.040],r=.0098))
