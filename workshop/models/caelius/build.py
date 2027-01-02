# Centurion Marcus Caelius menurut batu nisannya di Bonn: medali, torques, gelang, mahkota daun ek, tongkat anggur
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/roman/kit.py').read(),'roman/kit.py','exec'))
Z=Zirah('caelius'); K=Z.K
Z.bahan('besi','besi_tempa','besi_gelap','besi_terang','perunggu','perunggu_terang','linen','linen_cawat','kulit_sabuk','tali_kulit','kulit_sarung','sol','kayu_tombak','kayu_gagang','kayu','kayu_perisai','tali_pegangan','tepi_perisai','kulit','tepi_sepatu','kuningan','tulang_gagang','gelap','perak','emas_sepuh','kayu_anggur','rambut_kepala',wol_tunik='wol_halus #ded4bd',wol_leher='wol_halus #d3c5a2',kulit_zirah='kulit #a98345',lidah='kulit #cdbb93',rumbai='linen #c2b08a',wol_jubah='wol_halus #7d392c',kulit_sepatu='kulit #4a3022',tali_gelap='kulit #4a3022',daun_ek='daun_salam #55702f',biji='kayu #a67c3c')
Z.cawat('cawat','linen_cawat',sabuk=None,turun=-.80)
Z.sepatu_tali('sepatu','kulit_sepatu',tinggi=.095)
Z.tunika(hem=-1.060,lengan=.19)
Z.focale('tunik','wol_leher',ujung=0) if False else Z.focale('tunik','wol_leher')
Z.pteruges('zirah','lidah',y0=-.640,panjang=.175,n=20,lapis=2,kembang=.018,rumbai='rumbai')
otot_perunggu(Z,'zirah','kulit_zirah',y0=-.610,ptera=None,bahu=False,turun=.085,y_leher=-.205,k=0.)
for s0 in(.085,.020): Z.pteruges_bahu('zirah','lidah',s0=s0,s1=s0+.070,n=9,sudut=140)
Z._lidah_bahu('zirah','kulit_zirah',x=.105,lebar=.050,y0=-.235,a0=22,a1=150,teb=.0040,kaku=.5,gulung='kulit_zirah',bentuk=lambda e:1-.15*np.sin(e*np.pi))
Z.tambah_medan(('zirah__',))
F=Z.muka_badan(1); tl=lambda Pq,w=.0095:K.isi('medali__tali_gelap',[Sj.pita(Pq,u_(np.cross(np.gradient(Pq,axis=0),[0,0,1.])),.0030,w)])
def rapat(x,y,o=.0014): Q=F(x,y,o); Q[:,2]=np.maximum(N.gaussian_filter1d(Q[:,2],2.5,mode='nearest'),Q[:,2]-.0008); return Q
for sg in(1,-1): y=np.linspace(-.150,-.500,30); tl(rapat(0*y+sg*.082,y))
for y in(-.345,-.455): x=np.linspace(-.150,.150,34); tl(rapat(x,0*x+y))
def cakram(x,y,R,gambar,bahan='perak'):
    q=np.array([F(np.array([x+R*.8*np.sin(a)]),np.array([y+R*.8*np.cos(a)]),0.)[0] for a in np.linspace(0,2*np.pi,13)[:-1]]); c=q.mean(0); n=np.linalg.svd(q-c)[2][2]; n*=np.sign(n[2]); c=c+n*(max(float(((q-c)@n).max()),float((F(np.array([x]),np.array([y]),0.)[0]-c)@n))+.0040); ux=u_(np.cross([0,1.,0],n)); uy=np.cross(n,ux); R_=np.stack([ux,n,np.cross(ux,n)],1); bubut(K,f'medali__{bahan}',[-.003,-.0028,.0015,.0040,.0042,.0026,.0024],[.0003,R*.98,R,R*.965,R*.90,R*.85,.0003],44,R=R_,T=c); Fd=lambda a,b,o=0.:(lambda a,b,o:c+ux*a[...,None]+uy*b[...,None]+n*(o+.0024)[...,None])(*KET(a,b,o)); gambar(Fd,R*.82); return c,n
def singa(Fd,R):
    w=wajah_bulat(0,0,R*.62,R*.34); timbul(K,'medali__perak',Fd,w,1.,(-R*.68,R*.68),(-R*.68,R*.68),45,45,.0002,topeng_=lambda x,y:np.hypot(x,y)>R*.66); K.bola('medali__perak',Fd(0.,-R*.18,R*.38),R*.20,(1.25,.8,.9),2)
    for r_,n_,l in((R*.66,14,R*.20),(R*.82,18,R*.18)): [K.pipa('medali__perak',np.array([Fd(r_*np.sin(a),r_*np.cos(a),R*.16),Fd((r_+l*.6)*np.sin(a+.12),(r_+l*.6)*np.cos(a+.12),R*.14),Fd((r_+l)*np.sin(a),(r_+l)*np.cos(a),R*.03)]),np.array([R*.09,R*.08,R*.015]),ns=6) for a in np.arange(n_)*2*np.pi/n_]
def medusa(Fd,R):
    w=wajah_bulat(0,0,R*.58,R*.34); timbul(K,'medali__perak',Fd,w,1.,(-R*.64,R*.64),(-R*.64,R*.64),51,51,.0002,topeng_=lambda x,y:np.hypot(x,y)>R*.62); rg=np.random.default_rng(2)
    for i in range(16): a=-2.5+5.*i/15; e=np.linspace(0,1,9); rr=R*(.60+.32*e); aa=a+.22*np.sin(e*6+i); K.pipa('medali__perak',Fd(rr*np.sin(aa),rr*np.cos(aa),R*(.20-.16*e)),R*.085*(1-.75*e),ns=6)
    [K.pipa('medali__perak',Fd(sg*R*np.array([.50,.42,.22,.0,-.10]),-R*np.array([.35,.62,.74,.66,.80]),R*.12+0*np.arange(5)),R*.055,ns=6) for sg in(1,-1)]
def pemuda(Fd,R):
    w=wajah_bulat(0,-R*.05,R*.55,R*.36); timbul(K,'medali__perak',Fd,w,1.,(-R*.62,R*.62),(-R*.66,R*.58),45,45,.0002,topeng_=lambda x,y:np.hypot(x,y+R*.05)>R*.59)
    for i in range(13): a=-1.9+3.8*i/12; K.bola('medali__perak',Fd(R*.68*np.sin(a),R*.68*np.cos(a),R*.10),R*.15,(1,1,.7),1); i%2 and K.pipa('medali__perak',np.array([Fd(R*.60*np.sin(a),R*.60*np.cos(a),R*.24),Fd(R*.86*np.sin(a+.1),R*.86*np.cos(a+.1),R*.16)]),np.array([R*.10,R*.01]),ns=6)
cakram(0,-.345,.066,medusa); cakram(.106,-.330,.050,pemuda) if False else [cakram(sg*.108,-.340,.046,pemuda) for sg in(1,-1)]; [cakram(sg*.070,-.455,.050,singa) for sg in(1,-1)]
for sg in(1,-1):      # torques berbentuk tapal kuda di dada atas, terbuka ke bawah, dan kepala singa di puncak bahu
    a=np.linspace(W(-144),W(144),41); Pq=F(sg*.066+.046*np.sin(a),-.236+.040*np.cos(a),.0100); Pq[:,2]=np.maximum(Pq[:,2],N.gaussian_filter1d(Pq[:,2],4,mode='nearest')); K.pipa('medali__emas_sepuh',Pq,.0098*np.interp(np.linspace(0,1,41),[0,.1,.5,.9,1],[.8,.85,1.1,.85,.8]),ns=12); [K.bola('medali__emas_sepuh',Pq[i],.0125,(1,1.1,1),2) for i in(0,-1)]; y=np.linspace(-.150,-.205,8); tl(rapat(0*y+sg*.066,y),.0110)
    c=np.array([sg*.120,-.120,.030]); d=u_(np.array([sg*.30,.80,.55])); r=float(radius(np.minimum(Z.B,Z.L),Z.lo,Z.h,np.array([[sg*.115,-.200,0.]]),d[None],.3)[0]); c=np.array([sg*.115,-.200,0.])+d*(r+.004); ux=u_(np.cross([0,0,1.],d)); uy=np.cross(d,ux); uy=uy if uy[2]<0 else uy; R_=np.stack([ux,d,np.cross(ux,d)],1); bubut(K,'medali__perak',[-.004,-.0038,.002,.0045,.0040,.0030],[.0003,.039,.040,.0375,.034,.0003],36,R=R_,T=c); uq=np.cross(d,ux); singa(lambda a_,b_,o=0.:(lambda a_,b_,o:c+ux*a_[...,None]+uq*(b_)[...,None]*(1 if (uq@np.array([0,.3,-1.]))>0 else -1)+d*(o+.003)[...,None])(*KET(a_,b_,o)),.034)
Z.gelang_lengan('medali','emas_sepuh',ALL-.062,ALL-.014,1,sudut=179.5,teb=.0020,naik=.0026,tumpang=1.,cembung=.0012,kembang=0.,nu=45,nv=5)
Z.jubah_mulus('jubah','wol_jubah',y1=-1.38,geser=-72,lebar=44,lipat=.020,ruang=.030,nl=7)
Z.rambut(janggut=False,nm='rambut',tebal=.0075)
karangan_daun(Z,'daun_ek',y=.056,pj=.040,lb=.024,n=19,lapis=3); Pm=karangan_daun(Z,'daun_ek',y=.080,pj=.038,lb=.023,n=17,lapis=2); p=Pm(0.,.012)+[0,-.012,.004]; bubut(K,'kabuto_kubah__emas_sepuh',[-.004,-.0038,.0005,.0022,.0012],[.0003,.0200,.0210,.0190,.0003],32,R=np.stack([[1.,0,0],[0,0,1.],[0,-1.,0]],1),T=p)
for i in range(10): a=(.35+.28*i)*(1 if i%2 else -1); p=Pm(a,.012,-.012); K.bola('kabuto_kubah__biji',p,.0058,(.9,1.3,.9),2)
T=Kaku(); vitis(T,L=.90,atas=.34,r=.0100)
Z.ikut=dict(rambut='helm')
Z.selesai(['cawat','sepatu','tunik','zirah','medali','jubah','helm','tongkat'],'helm',kanan=dict(K=T,grup='tongkat',nama='tongkat',r=.0100,titik=(-.33,-.54,.26),poros=(.25,1.,.10)))
