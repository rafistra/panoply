# Penunggang Karoling sekitar 885 menurut gambar Yoab di Psalterium Aureum: brunia sisik selutut, helm berpinggir runcing, jubah merah, tombak bersayap, perisai berlengkung paku
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/europe/early.py').read(),'europe/early.py','exec'))
Z=Zirah('karoling'); K=Z.K
Z.bahan('baja','besi','besi_gelap','linen','kulit_muda','kulit_sabuk','tali_kulit','kulit_sarung','sol','kayu_tombak','papan','tepi_perisai','tali_pegangan','gagang','rambut_kepala',celana_='linen #e8e0cc',lilitan='linen #cfc3a4',sepatu_h='kulit #4b7048',sepatu_t='kulit #324c31',wol_tunik='wol_halus #d9c9a0',pita_tunik='pita #5f7d4c',alas='kulit #4d4334',sisik_a='logam_kilap #b4bcc4',sisik_b='logam_kilap #c8b98c',tepi_zirah='kulit_muda #ddd0ab',hitam='polos #1d1a19',merah='wol_halus #b8401f',tepi_merah='pita #8d2c17',helm_k='logam_kilap #b9ad8c',helm_h='logam_kilap #6f8a6c',sepuh='perunggu_terang #cf9f4c',muka='wol_halus #b9431f',pucat='polos #e2d8bd')
Z.celana('celana','celana_',bawah=-1.52,prof=((-.72,.007),(-.95,.009),(-1.10,.006),(-1.20,.003),(-1.55,.0012)),n=9000)
lilitan(Z,'lilit','lilitan',-1.170,gel=.050)
Z.sepatu('sepatu','sepatu_h',tinggi=.046,tepi='sepatu_t',lancip=.012)
Z.baju('tunik','wol_tunik',hem=-1.10,lengan=ALL-.010,longgar=.003,lengan_prof=[(0,.003),(.25,.006),(.42,.006),(ALL,.0015)],kibar=.034,lipat=.018,tepi='pita_tunik',tepi_w=.016,tepi_di=('lengan','leher'),ikat=-.590,leher=-.136,n=13000)
Z.baju('zirah','alas',hem=-1.030,lengan=.240,tebal=.0050,longgar=.003,lengan_prof=[(0,.004),(.240,.009)],kibar=.032,lipat=.004,leher=-.150,kerut=0,belah=[('depan',-.80),('belakang',-.80)],tepi='tepi_zirah',tepi_w=.034,tepi_di=('hem',),n=12000)
st=.0285
for i,b in enumerate(('sisik_a','sisik_b')):
    Z.badan_lempeng('zirah',b,-.992+i*st,-.165,w=.033,h=.044,step=2*st,jenis='sisik',nt=3,na=3,lengan_batas=.205); Z.lengan_lempeng('zirah',b,s0=-.100+i*st,s1=.262,w=.031,h=.042,step=2*st,jenis='sisik',nt=3)
buang_sisik(Z,('zirah__sisik_a','zirah__sisik_b')); isi_sisik(Z,'zirah','alas',('sisik_a','sisik_b')); Z.tambah_medan(('zirah__sisik_a','zirah__sisik_b'))
# titik hitam di tepi bawah
U=np.minimum(Z.B,.2)
for a in np.linspace(0,360,45)[:-1]:
    if min(abs(a),abs(a-360),abs(a-180))<5: continue
    d=np.array([np.sin(W(a)),0,np.cos(W(a))]); r=float(radius(U,Z.lo,Z.h,np.array([[0,-1.012,Z.CZ]]),d[None],.42)[0]); paku(K,'zirah__hitam',np.array([[0,-1.012,Z.CZ]])+d*(r+.0002),d[None],.0062,.0022)
Z.sabuk('sabuk','kulit_sabuk',y=-.592,w=.0150,logam='sepuh',ujung=.15)
LB=.77; lb=[(0,.0265),(.3,.0252),(.7,.0215),(.90,.0160),(.97,.0085),(1,.0004)]; KP=Kaku(); g=sarung_pedang(KP,LB,lb,logam='sepuh',gelang=(.07,.17),nm='pedang',ujung=.050); palang_pedang(KP,'pedang__besi_gelap',.012,L=.050,h=.0075,t=.0100); gagang_pedang(KP,'pedang__gagang'); palang_pedang(KP,'pedang__besi_gelap',-.052,L=.035,h=.0060,t=.0098)
for x,h,w in((0,.0235,.0112),(.0200,.0155,.0088),(-.0200,.0155,.0088)): e=np.linspace(0,1,7); balok(KP,'pedang__besi_gelap',-.057-e*h,np.maximum(w*np.sqrt(np.clip(1-e**2.6,0,1)),.0012),np.maximum(.0094*np.sqrt(np.clip(1-e**2.6,0,1)),.0010),2.3,x=x)
for k in range(3):      # hiasan tiga daun di sabuk pedang
    a=W(90+120*k); balok(KP,'pedang__sepuh',np.linspace(-.0035,.0200,6),np.array([.0035,.0062,.0076,.0072,.0050,.0008]),np.array([.0016,.0018,.0018,.0018,.0014,.0006]),2.4,nn=10,ke=lambda Q,a=a:np.stack([Q[...,1]*np.cos(a)-Q[...,0]*np.sin(a),.130+Q[...,1]*np.sin(a)+Q[...,0]*np.cos(a),.0100+Q[...,2]],-1))
Z.gantung(KP,g,sisi=1,logam='sepuh'); Z.tambah_medan(('pedang',))
Z.jubah_mulus('jubah','merah',y1=-1.12,geser=-60,lebar=66.,lipat=.017,tepi='tepi_merah',tepi_w=.016,bros='sepuh',halangan=('pedang__',))
# ================= helm berpinggir =================
Z.rambut(janggut=True,n=4000); ringan(K,'janggut__rambut',.55)
rm=lambda t:(lambda a:.020*np.exp(-(a/.30)**2)-.034*(.5-.5*np.cos(a))**1.4)(np.abs(np.arctan2(np.sin(t),np.cos(t))))
H=Helm(Z,AX=.1010,AF=.1195,AB=.1240,Yb=.036,Yt=.178,pang=2.1,rim=rm,profil=[(0,1),(.20,.97),(.42,.885),(.62,.755),(.80,.565),(.92,.345),(1,.03)])
H.kubah('helm_h',teb=.0016,gulung=0,lapis='kulit_muda')
ab=lambda t:np.abs(np.arctan2(np.sin(t),np.cos(t))); H.pinggiran('helm_k',lebar=lambda t:.0095+.010*np.exp(-((ab(t)-1.5)/.6)**2)+.050*np.exp(-((ab(t)-np.pi)/.42)**2),turun=lambda t,v:.20+.55*np.exp(-((ab(t)-np.pi)/.7)**2)*v,gulung=.0022)
q=H.tahap('pita',20,[0,.06,.04]); t=np.linspace(-np.pi,np.pi,73); H.putar(f'{q}__helm_k',H,t,np.linspace(.0,.105,4),.0016,.0018); K.pipa(f'{q}__helm_k',H(t,0*t+.106,.0028)[:-1],.0016,True,ns=5); a=np.linspace(-np.pi,np.pi,29)[:-1]+.11; paku(K,f'{q}__hitam',H(a,0*a+.052,.0032),H.n(a,0*a+.052),.0026,.0014)
qj=H.tahap('jambul',12,[0,.13,0]); ta,fa=H.garis_puncak(.0115,.07,61); tb,fb=H.garis_puncak(-.0115,.07,61); K.lembar(f'{qj}__helm_k',lambda u,v,o=0.:(lambda i,w:(H(ta,fa,.0006)[i]*(1-w)+H(tb,fb,.0006)[i]*w)+H.n(*H.garis_puncak(0.,.07,61))[i]*(.0016*(1-(2*w-1)**2)+np.asarray(o)[...,None] if np.ndim(o) else .0016*(1-(2*w-1)**2)+o))(np.clip(np.round(np.asarray(u)),0,60).astype(int),np.asarray(v)[...,None]),np.arange(61),np.linspace(0,1,5),.0,.0016,H.luar) if False else None
tc,fc=H.garis_puncak(0.,.07,61); P0=H(tc,fc,.0014); n0=H.n(tc,fc); n0[:,0]=0; n0=u_(N.gaussian_filter1d(n0,2,axis=0,mode='nearest')); gunduk(K,f'{qj}__helm_k',P0,n0,.0125,.0034,pang=3.2,nj=10); gunduk(K,f'{qj}__helm_k',P0+n0*.0030,n0,.0030,.0052*np.interp(np.linspace(0,1,61),[0,.12,.5,.88,1],[.6,1,1.25,1,.6]),nj=7)
p=H(0.,.060,.0030); n=u_(H.n(0.,.060)); u=np.array([1.,0,0]); R=np.stack([u,n,np.cross(u,n)],1); e=np.linspace(0,np.pi/2,6); bubut(K,f'{qj}__sepuh',np.r_[-.002,np.sin(e)*.0080],np.r_[.0120,np.maximum(np.cos(e)*.0120,.0002)],22,R=R,T=p); aa=np.linspace(0,2*np.pi,25)[:-1]; K.pipa(f'{qj}__helm_k',p+.0132*(np.cos(aa)[:,None]*u+np.sin(aa)[:,None]*np.cross(u,n)),.0017,True,ns=5)
H.tali_dagu(z=.018)
# ================= tombak bersayap dan perisai =================
T=Kaku(); tombak_lengkap(T,-1.10,.98,.36,.0125,'tombak',bentuk=((0,.24,.36,.52,.84,1),(.0085,.0092,.0135,.0200,.0120,.0006)),besi='baja')
for s_ in(1,-1): keping(T,'tombak__baja',np.array([(0,0),(.030,-.003),(.037,.004),(.030,.011),(0,.016)])*[s_,1],-.0022,.0022,lambda Q,s_=s_:np.stack([Q[:,0]+s_*.0070,Q[:,1]+1.010,Q[:,2]],1))
S=Kaku(); RS,cb=.400,.062; dl,bl=perisai_lingkar(S,RS,cb,TK=.009,tepi='pucat',rt=.0058); papan_hemat(S,RS,cb,.009); zf=lambda r:-cb*(np.asarray(r)/RS)**2; R_=np.array([[1.,0,0],[0,0,-1.],[0,1.,0]]); ru=.070
bubut(S,'perisai__besi',np.array([.0008,.0030,.0036,.0060,.030,.050,.064,.078,.092,.104,.1050]),np.array([1.34,1.33,1.03,1.,.95,.80,.58,.34,.17,.075,.004])*ru,40,R=R_) if False else bubut(S,'perisai__besi',np.array([.1050,.104,.092,.078,.064,.050,.030,.0060,.0036,.0030,-.0020]),np.array([.004,.075,.17,.34,.58,.80,.95,1.,1.03,1.33,1.34])*ru,40,R=R_)
a=np.arange(6)*np.pi/3; paku(S,'perisai__besi',np.stack([1.18*ru*np.sin(a),1.18*ru*np.cos(a),0*a+.0030],1),[[0,0,1.]],.0046,.0030)
t=np.linspace(0,2*np.pi,73); rr=.372; gunduk(S,'perisai__pucat',np.stack([rr*np.sin(t),rr*np.cos(t),zf(rr)+0*t],1),[0,0,1.],.0095,.0022,pang=4,nj=6,tutup=False); a=np.linspace(0,2*np.pi,53)[:-1]; paku(S,'perisai__hitam',np.stack([rr*np.sin(a),rr*np.cos(a),0*a+zf(rr)+.0020],1),[[0,0,1.]],.0050,.0022)
for k in range(8):      # lis logam melengkung dari tonjolan ke tepi
    e=np.linspace(0,1,19); r=.084+(.368-.084)*e; a=2*np.pi*k/8+.95*e**1.35; p=np.stack([r*np.sin(a),r*np.cos(a),zf(r)],1); gunduk(S,'perisai__pucat',p,[0,0,1.],.0072,.0021,pang=4,nj=6); j=np.arange(2,18,2); paku(S,'perisai__hitam',p[j]+[0,0,.0019],[[0,0,1.]],.0042,.0020)
Z.ikut=dict(janggut='helm'); hitung(Z,24,T=T,S=S)
Z.selesai(['celana','lilit','sepatu','tunik','zirah','sabuk','pedang','jubah','helm','tombak','perisai'],'helm',kanan=dict(K=T,grup='tombak',nama='tombak',r=.0125,titik=(-.41,-.52,.215),lantai=-1.112),perisai=dict(K=S,dalam=dl,belakang=bl,HZ=[0,0,-.046],r=.0098))
