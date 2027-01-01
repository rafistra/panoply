# Prajurit Venesia di Khalkis sekitar 1470 dari temuan zirah Khalkis: brigandin beludru merah, barbuta berhidung
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/greek/kit.py').read(),'greek/kit.py','exec'))
Z=Zirah('khalkis'); K=Z.K
Z.bahan('rantai','baja','besi','besi_tempa','kuningan','linen','kulit_sabuk','tali_kulit','kulit_sarung','sol','gagang','tepi_sepatu','kulit',hose='wol_halus #6e2627',kulit_sepatu_='kulit #5b3b25',beludru_='beludru #8a2427',tali_merah='kulit #7e2a26',sarung_kulit_='kulit #7a5234',lapis='linen #cbbd9c')
Z.celana('celana','hose',bawah=-1.545,prof=((-.72,.003),(-.95,.003),(-1.10,.0025),(-1.20,.0015),(-1.55,.0010)),lipat=.0012)
Z.sepatu('sepatu','kulit_sepatu_',tinggi=.050,tepi='tepi_sepatu',lancip=.016)
Z.kaki_pelat('baja',y0=-.845,sayap=.050,y_kaki=-1.530)
Z.baju('rantai','rantai',hem=-.875,lengan=.300,tebal=.0052,longgar=.002,lengan_prof=[(0,.004),(.22,.006),(.30,.008)],kibar=.026,lipat=.008,leher=-.100,ikat=-.590,n=24000)
Z.gelang_lengan('lengan','baja',.085,.225,1,sudut=84.,teb=.0014,naik=.0040,tumpang=1.,cembung=.0030,kembang=.0,nu=27,nv=9)
Z.pelindung_lengan('lengan','baja',x0=-.040,sudut=158,siku=.024,tali='tali_kulit',tepi=.0018,relief=lambda a,x:.0020*np.exp(-(a/.08)**2)+.020*np.exp(-((x+.014)/.026)**2)*np.clip(1-a**2,0,1))
K2=Kaku(); Tl=Z.lengan_tabung(-.040,.06,.0060); c=Tl(np.array([W(30)]),np.array([-.004]))[0]; n_=u_(Tl.luar(c[None])[0]); d=u_(AF2-n_*(AF2@n_)); t_=np.cross(d,n_); r_=np.linspace(.02,1,10); an=np.linspace(0,2*np.pi,33); Sy=lambda r,a:(lambda r,a:c+(r*.052*np.cos(a))[...,None]*t_+(r*.064*np.sin(a))[...,None]*d+(.006+.010*r**2)[...,None]*n_)(*np.broadcast_arrays(np.asarray(r,float),np.asarray(a,float))); K2.lembar('lengan__baja',Sy,r_,an,0.,.0014,lambda Q:0*Q+n_); K2.pipa('lengan__baja',Sy(0*an[:-1]+1,an[:-1]),.0018,True,ns=6); paku(K2,'lengan__besi_tempa',Sy(np.array([.02]),np.array([0.]))+n_*.001,n_[None],.0050,.0030); Z._anggota(K2,'hasta_')
Z.sarung_tangan('sarungtangan','sarung_kulit_',tebal=.0018,lengan=.020)
K2=Kaku(); ax=AF2; out=u_(np.array([1.,0,0])-ax*ax[0]); sd=np.cross(ax,out); hd=HD
def man(u,v):      # manset melebar dan pelat punggung tangan
    u,v=np.broadcast_arrays(np.asarray(u,float),np.asarray(v,float)); x=-.070+.165*v; r0=np.interp(v,[0,.35,.45,.62,1],[.060,.041,.039,.046,.044]); a=u*W(1)*np.interp(v,[0,.4,.5,1],[150,150,80,66]); rz=np.interp(v,[0,.35,.45,.62,1],[1.,.95,.90,.62,.52]); x=x+.016*(1-np.abs(u))*np.clip((v-.8)/.2,0,1); return hd+x[...,None]*ax+(r0*rz*np.cos(a)+.0025*np.exp(-(u/.07)**2))[...,None]*out+(r0*np.sin(a))[...,None]*sd
u=np.linspace(-1,1,29); v=np.linspace(0,1,21); K2.lembar('sarungtangan__baja',man,u,v,0.,.0015,lambda Q:(Q-hd)-((Q-hd)@ax)[...,None]*ax); bd=np.concatenate([man(u,0*u),man(0*v+1,v),man(u[::-1],0*u+1),man(0*v-1,1-v)]); K2.pipa('sarungtangan__baja',bd,.0016,True,ns=6); Z.tempel_tulang(K2,hd+ax*.03)
# brigandin: kain beludru berpaku, dibuka di depan
Z.baju('zirah','beludru_',hem=-.805,lengan=.030,tebal=.0060,longgar=.005,kibar=.030,lipat=.003,leher=-.158,leher_lebar=.03,ikat=-.580,cekik=.004,kerut=0,tepi='tali_merah',tepi_w=.006,tepi_di=('leher','hem','lengan'))
F=Z.keliling_badan(-.815,-.20,.0004); P_=[];N_=[]
def deret(t,y): p=F(np.asarray(t,float),np.asarray(y,float),.0004); P_.append(p); N_.append(u_((p-[0,0,Z.CZ])*[1,0,1]))
yy=np.arange(-.790,-.235,.0215)
for td in(10,34,62,92,118,146,180): [deret(W(sg*td)+0*yy[(np.abs(td-90)>48)|(yy<-.390)],yy[(np.abs(td-90)>48)|(yy<-.390)]) for sg in((1,-1) if td<180 else (1,))]
for y in(-.790,-.640,-.585,-.480): t=np.linspace(W(12),W(348),62); deret(t,0*t+y)
P_=np.vstack(P_); N_=np.vstack(N_); k=P_[:,1]<-.02; paku(K,'zirah__kuningan',P_[k],N_[k],.0038,.0022)
y=np.linspace(-.800,-.195,40); [K.pipa('zirah__tali_merah',F(0*y+sg*.030,y,.0006),.0020,ns=5) for sg in(1,-1)]
for yb in(-.300,-.385,-.470,-.555,-.640): t=np.linspace(-.34,.30,13); K.isi('zirah__tali_merah',[Sj.pita(F(t,0*t+yb,.0020),np.repeat([[0,1.,0]],13,0),.0024,.0080)]); g0=F(np.array([.02]),np.array([yb]),.0042)[0]; K.pipa('zirah__kuningan',g0+np.array([[x,y_,0] for x,y_ in((-.010,-.011),(.010,-.011),(.010,.011),(-.010,.011))]),.0017,True,ns=5); K.pipa('zirah__kuningan',g0+np.array([[-.010,0,.001],[.009,0,.002]]),.0013,ns=5); paku(K,'zirah__kuningan',F(np.array([-.32,.28]),np.array([yb,yb]),.0034),F(np.array([-.32,.28]),np.array([yb,yb]),.01)-F(np.array([-.32,.28]),np.array([yb,yb]),0.),.0040,.0022)
H=Helm(Z,AX=.1000,AF=.1210,AB=.1260,Yb=.046,Yt=.190,pang=2.1,profil=[(0,1),(.20,.985),(.42,.90),(.62,.75),(.80,.53),(.92,.31),(1,.05)]); H.kubah('baja',gulung=0); H.rusuk_puncak('baja',x=0.,r=.0030)
H.dinding_garis('baja',[(180,.142),(155,.138),(130,.128),(108,.122),(88,.126),(68,.134),(54,.136),(54,.136),(49,.110),(47,.070),(45,.034),(36,.012),(24,.006),(14,.012),(8,.026),(6.5,.032),(6.5,.032),(6,.054),(6,.054),(0,.056)],lu=lambda t,d:.018*np.clip((d-.085)/.05,0,1)**2*ss((q_(t)-115)/40)-.007*np.sin(np.clip(d/.13,0,1)*np.pi)*ss((q_(t)-80)/40)+.006*np.clip(1-q_(t)/30,0,1)*np.clip(d/.05,0,1),rr=.0022)
q=H.tahap('paku',30,[0,.05,.04]); a=W(np.arange(0,360,24.)+12); paku(K,f'{q}__kuningan',H(a,0*a+.07,.0014),H.n(a,0*a+.07),.0050,.0030)
KP=Kaku(); LB=.79; lb=[(0,.0235),(.4,.0200),(.8,.0140),(.95,.0080),(1,.0004)]; g=sarung_pedang(KP,LB,lb,logam='besi_tempa',gelang=(.05,.18),nm='pedang'); SB=dict(w=.0120); Z.sabuk('pedang','kulit_sabuk',y=-.598,w=.0120,logam='kuningan',ujung=.12); Z.gantung(KP,g,sisi=1)
T=Kaku(); pedang_tangan(T,'pedang',LB,lb,logam='baja',hias='besi',palang=.070,GP=.055,bong='cakram',br=.022)
Z.selesai(['celana','sepatu','betis','paha','rantai','lengan','zirah','sarungtangan','helm','pedang'],'helm',kanan=dict(K=T,grup='pedang',nama='pedang',r=.0135,titik=(-.36,-.60,.25),poros=(-.20,1.,.42),mata=(0,-.4,1.)))
