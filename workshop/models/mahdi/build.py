# Prajurit Ansar sekitar 1890 menurut jibba V&A CIRC.563-1967, foto dalam buku Neufeld 1899, dan pedang serta perisai Penn Museum
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/africa/kit.py').read(),'africa/kit.py','exec'))
Z=Zirah('mahdi'); K=Z.K
Z.bahan('besi','kuningan','tali_kulit','gagang','kayu_tombak','tali_pegangan',sol='kulit #6a4427',tali_sandal='kulit #553420',sirwal='linen #e8dfca',jibba='katun #d8c9a8',pinggir='katun #1f2138',cokelat='wol_halus #a66c36',biru='wol_halus #1a172c',karat='wol_halus #874a30',biru_abu='wol_halus #4b5468',garis='katun #241f22',ikat='linen #ece5d4',serban='katun #ebe4d4',takia='linen #b89b62',kayu_manik='polos #2b1b13',rambut_kepala='polos #17110e',kulit_sarung='kulit #6b3320',muka='kulit #43372d',tepi_perisai='kulit #352a22',papan='kulit #4a3c30',lubang='polos #17120f')
Z.celana('sirwal','sirwal',bawah=-1.390,prof=((-.72,.022),(-.90,.040),(-1.10,.042),(-1.25,.040),(-1.42,.036)),gombrong=.014,lipat=.010,n=12000)
Z.sandal('sandal','sol','tali_sandal',tebal=.0085,lebih=.0060,jenis='jepit',lebar=.0090,ikat=0)
Z.baju('jibba','jibba',hem=-1.150,lengan=.400,longgar=.006,lengan_prof=[(0,.012),(.20,.022),(.400,.040)],kibar=.050,lipat=.010,nl=7,leher=-.136,dekolte=.075,tepi='pinggir',tepi_w=.0100,tepi_di=('leher','hem','lengan'),n=24000)
for t0 in(0,180):
    for b,w,y0,y1 in(('cokelat',.080,-.330,-.553),('biru',.0725,-.583,-.773),('cokelat',.0775,-.813,-1.033)): Z.jalur('jibba',b,t0,0.,w,y0,y1,off=.0012,teb=.0020,nu=17)
    for y in(-.570,-.784,-.797): Z.jalur('jibba','garis',t0,0.,.118,y,y-.0045,off=.0008,teb=.0012,nu=21,nv=3)
for sg in(1,-1): [Z.jalur('jibba',b,sg*90,0.,.055,y0,y1,off=.0012,teb=.0020,nu=11,halus=(2.,2.5)) for b,y0,y1 in(('cokelat',-.690,-.840),('biru_abu',-.870,-1.040))]
T_,ke_,_=Z.di_anggota('lengan',.030,.270,.0012); K2=Kaku(); [K2.lembar(f'jibba__{b}',lambda a,v,x0=x0,L=L:T_(np.asarray(a),x0+L*np.asarray(v),.0004),np.linspace(-.95,.95,21),np.linspace(0,1,15),0.,.0020,lambda Q:T_.luar(Q)) for b,x0,L in(('biru',.020,.115),('karat',.140,.110))]; Z.pasang_anggota(K2,'lengan_')
T_,ke_,_=Z.di_anggota('hasta',.045,.105,.0012); K2=Kaku(); K2.lembar('jibba__karat',lambda a,v:T_(np.asarray(a),.020+.042*np.asarray(v),.0004),np.linspace(-.50,.50,13),np.linspace(0,1,7),0.,.0020,lambda Q:T_.luar(Q)); Z.pasang_anggota(K2,'hasta_')
# kain pinggang putih, simpul di depan, dan satu kain dari bahu kiri
[Z.pita_lebar('ikat','ikat',[(.100,-.140,-.004*z),(.066,-.230,.112*z),(-.045,-.400,.135*z),(-.130,-.540,.080*z),(-.150,-.580,.050*z)],w=.044,teb=.0030,off=.0026,nu=11,lipat=.0026) for z in(1,-1)]; Z.tambah_medan(('ikat',))
Z.gulungan('ikat','ikat',y=-.535,n=5,r=.0150,jarak=.0205,kusut=.004,t_simpul=14)
for t0,y1,lb in((9,-.930,.034),(21,-.860,.030)): Z.celemek('ikat','ikat',y0=-.610,y1=y1,t0=t0,lebar=lambda v,lb=lb:lb+.012*v,tebal=.0036,ruang=.0060,lipat=.008,nl=3,rumbai=('ikat',.022,16))
Z.ys=-.620; Z.kaskara('pedang',pit=(64,70,76),yaw=(-12,-5,2),zz=(-.140,-.115,-.090))
Z.kalung_manik('tasbih','kayu_manik',y=-.140,r=.0042,turun=.190,n=1,jarak=.0086)
Z.rambut(janggut=True)
H=Z.sorban('serban',AX=.1200,AF=.1370,AB=.1400,Yb=.032,Yt=.150,n=6,dalam=.0080,miring=.95); H.puncak('takia',profil=((-.016,.056),(.002,.055),(.014,.046),(.022,.028),(.026,.0006)),nm='takia'); tirai_tengkuk(H,'serban',lambda v:.032+.012*v,.290,nm='ujung',teb=.0034,lipat=.004,nl=3,nu=25,nv=41,ruang=.019)
T=Kaku(); tombak_lengkap(T,-1.112,.500,.25,.0110,'tombak',bentuk=((0,.14,.24,.48,.80,1),(.0090,.0095,.0240,.0325,.0190,.0006)),besi='besi')
S=Kaku(); Rp=.275; SB=bundar(Rp,.012); SF=lambda u,v:(lambda q:q+np.stack([0*q[...,0],0*q[...,0],.100*ss((.118-np.hypot(q[...,0],q[...,1]))/.118+.0)+.0016*np.sin(np.hypot(q[...,0],q[...,1])*210)*np.clip((np.hypot(q[...,0],q[...,1])-.13)/.03,0,1)],-1))(SB(u,v)); perisai_papan(S,SF,muka='muka',dalam='papan',TK=.006,nu=57,nv=57,rt=.0038,bundar=True,pegang=('tengah',-.046),paku_pegang=False)
for i in range(12): a_=i*np.pi/6+.2; p=np.array([.255*np.sin(a_),.255*np.cos(a_),SF(np.sin(a_)*.927,np.cos(a_)*.927)[...,2]]); S.pipa('perisai__lubang',np.array([p+[0,0,.0012],p-[0,0,.0080]]),.0055,ns=10)
dl,bk=dalam_dari(SB); Z.ikut=dict(janggut='helm',rambut='helm')
Z.selesai(['sirwal','sandal','jibba','ikat','pedang','tasbih','helm','tombak','perisai'],'helm',kanan=dict(K=T,grup='tombak',nama='tombak',r=.0110,titik=(-.41,-.52,.215),lantai=-1.116),perisai=dict(K=S,dalam=dl,belakang=bk(.007),HZ=[0,0,-.046],r=.0094))
