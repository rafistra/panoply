# Prajurit Archontiko makam T131 sekitar 525 SM: helm Iliria berlembar emas dan lembar emas di depan wajah
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/greek/kit.py').read(),'greek/kit.py','exec'))
Z=Zirah('archontiko'); K=Z.K
Z.bahan('besi','besi_tempa','perunggu','perunggu_terang','linen','kulit_sabuk','tali_kulit','kulit_sarung','sol','kayu_tombak','gading','kulit_perisai','tali_pegangan','tepi_sepatu','emas','gagang',emas_lembar='logam_kilap #d9ae4c',wol_ungu='wol_halus #6e3348',kulit_sepatu_='kulit #6f4a2c')
Z.sepatu('sepatu','kulit_sepatu_',tinggi=.060,tepi='tepi_sepatu')
for sg in(1,-1):
    T_,L_=Z.tungkai(-1.500,-1.590,.0032); [keping(K,'sepatu__emas_lembar',lambda a,y,o,T_=T_,sg=sg:(lambda q:(q+u_(T_.luar(q))*o)*[sg,1,1])(T_(np.asarray(a)/.045,np.asarray(y))),x*.045,.040,[(-.006,-.005),(.006,-.005),(0,.007)],o=.0042) for x in(-1.3,-.65,.65,1.3)] if False else None
Z.baju('tunik','wol_ungu',hem=-1.010,leher=-.135,lengan=.18,longgar=.005,lengan_prof=[(0,.005),(.18,.016)],kibar=.046,lipat=.026,ikat=-.60)
F=Z.keliling_badan(-1.02,-.18,.0005); tri=[(-.010,-.008),(.010,-.008),(0,.010)]; trb=[(x,-y) for x,y in tri]
for i in range(40): t=-np.pi+2*np.pi*i/40; keping(K,'tunik__emas_lembar',lambda a,y,o:F(np.asarray(a)/.19,y,o),t*.19,-.985,tri if i%2 else trb,o=.0022)
Fd_=Z.muka_badan(1); [keping(K,'tunik__emas_lembar',Fd_,.072*np.sin(a),-.165-.052*np.cos(a),trb if abs(a)<2 else tri,o=.0020) for a in np.linspace(-1.05,1.05,7)]
Z.sabuk('sabuk','kulit_sabuk',y=-.600,w=.0150,logam='perunggu',ujung=.12)
H=Helm(Z,AX=.1000,AF=.1200,AB=.1230,Yb=.034,Yt=.168,pang=2.15,profil=[(0,1),(.20,.985),(.42,.905),(.62,.77),(.80,.56),(.92,.34),(1,.03)]); H.kubah('perunggu_terang',gulung=0)
GA=[(180,.098),(155,.097),(130,.090),(114,.086),(98,.096),(80,.118),(62,.144),(46,.162),(36,.170),(31,.166),(31,.166),(30.5,.120),(30.5,.060),(30.5,.004),(30.5,.004),(16,.003),(0,.003)]
H.dinding_garis('perunggu_terang',GA,lu=lambda t,d:.018*np.clip((d-.055)/.04,0,1)**2*(q_(t)>118)-.004*np.sin(np.clip(d/.10,0,1)*np.pi)*np.clip((q_(t)-110)/30,0,1)); H.tepi_garis('perunggu_terang',jarak=.0042,titik=.0062,r=.0017)
H.rusuk_puncak('perunggu_terang',.031,.0030); H.rusuk_puncak('perunggu_terang',.0235,.0018,nm='rusuk_dalam'); H.rusuk_puncak('perunggu_terang',.038,.0014,nm='rusuk_dalam')
Fw=H.Fd; nmE=H.tahap('emas',34,[0,-.02,.08])+'__emas_lembar'; sirip=lambda u,v:.5+.5*np.cos(14*np.pi*(v+.22*np.abs(u)))*(np.abs(u)<.8)+.5*(np.abs(u)>.86)
aw=W(30.5)*RH
for sg in(1,-1):
    timbul(K,nmE,lambda u,v,o,sg=sg:Fw(sg*(aw+.0075+.0085+.0085*np.asarray(u)),-.088+.074*np.asarray(v),o),sirip,.0011,nu=13,nv=90,dasar=.0010)
    im=kanvas_abu(256,256); o=lukis(im); o.poli([(-.98,-.98),(.98,-.98),(.98,.98),(-.98,.98)],40); [o.garis([(.25*np.cos(a),.25*np.sin(a)),(.78*np.cos(a),.78*np.sin(a))],.15,230) for a in np.arange(12)*np.pi/6]; o.bulat((0,0),.20,255); o.garis([(-.92,-.92),(.92,-.92),(.92,.92),(-.92,.92),(-.92,-.92)],.04,220); hr=peta_tinggi(im)
    for a0,y0,B_ in((.098,-.030,0),(.088,-.100,0)): relief_di(K,nmE,Fw,hr,sg*a0,y0,.038,.038,.0020,n=27,dasar=.0010,potong=None)
    relief_di(K,nmE,lambda a,y,o:H(np.asarray(a)/.10,np.asarray(y)/H.LP,o),hr,sg*.118,.062,.038,.038,.0020,n=27,dasar=.0008,potong=None)
timbul(K,nmE,lambda u,v,o:H(np.asarray(u)*W(31),.010+.050*(np.asarray(v)+1),o),lambda u,v:sirip(v,u*1.2),.0011,nu=90,nv=13,dasar=.0010)
im=kanvas_abu(640,768); o=lukis(im,s=1.); W_=lambda x,y:(x,y)      # lembar emas di depan wajah: dua singa, lidah, pilin besar
for y in(.86,.02,-.80): [o.bulat((-.88+.196*i,y),.085,150,.055) for i in range(10)]; 
for y in(.78,.10,-.10,-.72): o.garis([(-.95,y),(.95,y)],.018,190)
singa_tegak(im,(.37,.285),.30,1); singa_tegak(im,(.63,.285),.30,-1)
for i in range(4): x=-.69+.46*i; [o.garis([(x+rr*np.cos(a),-.41+rr*.84*np.sin(a)) for a in np.linspace(0,2*np.pi,40)],.030,200) for rr in(.27,.19)]; o.bulat((x,-.41),.065,240,.055); i<3 and o.garis([(x+.10,-.20),(x+.23,-.41),(x+.36,-.62)],.030,200)
for sg in(1,-1): [o.garis([(sg*.94,.44),(sg*(.94-.17*np.cos(a)),.44+.15*np.sin(a))],.035,200) for a in np.linspace(-1.4,1.4,6)]
hm=peta_tinggi(im,1.1); nmT=H.tahap('topeng',33,[0,-.03,.14])+'__emas_lembar'; Ft=lambda u,v,o:Fw(np.asarray(u)*(aw+.004)*(1-.10*np.clip((np.abs(np.asarray(v))-.86)/.14,0,1)**2),-.0745+.0720*np.asarray(v),-.0045+.0085*np.exp(-(np.asarray(u)/.30)**2)*np.exp(-((np.asarray(v)-.05)/.45)**2)+np.asarray(o)); timbul(K,nmT,Ft,hm,.0040,nu=92,nv=108,dasar=0.); m=kisi(Ft(*np.meshgrid(np.linspace(-1,1,21),np.linspace(-1,1,21),indexing='ij'),-.0006)); s_=1 if m[1][:,2].sum()>0 else -1; K.tambah(nmT,(m[0],-m[1]*s_,m[2][:,::-1] if s_>0 else m[2])); q=np.linspace(-1,1,25); K.pipa(nmT,np.concatenate([Ft(q,0*q+1,0.),Ft(0*q+1,-q,0.)[1:],Ft(-q,0*q-1,0.)[1:],Ft(0*q-1,q,0.)[1:-1]]),.0011,True,ns=5)
Z.rambut(janggut=True)
Z.lembar_tangan('sarungtangan','emas_lembar',sisi=-1)
KP=Kaku(); g=sarung_xiphos(KP,LB=.50,gagang='gagang'); Z.telamon(KP,g)
KB=Kaku(); g=sarung_pedang(KB,.17,[(0,.0125),(.5,.0125),(.9,.0080),(1,.0008)],kulit='kulit_sarung',logam='perunggu',gelang=(.03,),nm='belati',gelang_h=.006,ujung=.018); gagang_pedang(KB,'belati__gagang',GP=.040,lilit=0); bonggol(KB,'belati__besi',-.040,'kacang',r=.011,t=.008); Z.gantung(KB,g,sisi=-1,tali='tali_kulit',tali_w=.0045)
T=Kaku(); b=_dua_tombak(T,bawah=-1.02,L=1.08,mata=.28,r=.0100)
S=Kaku(); dl,bl,HZ=aspis(S,R=.41,bibir=.050,muka='perunggu_terang',bibir_b='perunggu',porpax='emas_lembar')
Z.ikut=dict(janggut='tunik')
Z.selesai(['sepatu','tunik','sabuk','helm','sarungtangan','pedang','belati','tombak','perisai'],'helm',kanan=dict(K=T,grup='tombak',nama='dua tombak',r=.0170,titik=(-.41,-.53,.230),lantai=b),perisai=dict(K=S,dalam=dl,belakang=bl,HZ=HZ,r=.0082,hadap=65))
