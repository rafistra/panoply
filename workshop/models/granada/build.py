# Bangsawan prajurit Granada Nasrid sekitar 1480: marlota dan pedang jineta (Museo del Ejercito, Toledo), helm Met 1983.413, adarga KHM C 195, lukisan Sala de los Reyes (Alhambra).
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/greek/kit.py').read(),'greek/kit.py','exec'))
_sl=Zirah.sandal; _s=open('/home/claude/zirah/bengkel/africa/kit.py').read().replace("exec(compile(open('/home/claude/zirah/bengkel/eastern/kit.py').read(),'eastern/kit.py','exec'))",''); exec(compile(_s,'africa/kit.py','exec')); Zirah.sandal=_sl      # kit Yunani sudah memuat kit dasar
exec(compile(open('/home/claude/zirah/bengkel/europe/infantry.py').read(),'europe/infantry.py','exec'))
Z=Zirah('granada'); K=Z.K; D_=AS(Z)
# kain marlota: beludru merah dengan medali bercuping dan bunga bundar, digambar ulang secara sederhana
im=kanvas(512,512,'#8a1420'); T1,T2='#b5392f','#c9603c'
def cuping(cx,cy,r,n,w,tb=5):
    a=np.linspace(0,2*np.pi,241); q=r*(1+.10*np.abs(np.cos(n*a/2))-.05)
    for dx in(-1,0,1):
        for dy in(-1,0,1): garis(im,[(cx+dx+x,cy+dy+y) for x,y in zip(q*np.cos(a),q*np.sin(a))],w,tb)
def bunga(cx,cy,r):
    for dx in(-1,0,1):
        for dy in(-1,0,1):
            c=(cx+dx,cy+dy); bulat(im,c,r*.16,T2); 
            for k in range(8): a=k*np.pi/4; bulat(im,(c[0]+r*.34*np.cos(a),c[1]+r*.34*np.sin(a)),r*.10,T1)
            for k in range(16): a=k*np.pi/8; garis(im,[(c[0]+r*.50*np.cos(a),c[1]+r*.50*np.sin(a)),(c[0]+r*.80*np.cos(a),c[1]+r*.80*np.sin(a))],T1,3); bulat(im,(c[0]+r*.92*np.cos(a),c[1]+r*.92*np.sin(a)),r*.055,T2)
for cx,cy in((.5,.5),(0,0)): cuping(cx,cy,.30,6,T1); cuping(cx,cy,.345,6,T2,3); bunga(cx,cy,.22)
for cx,cy in((.5,0),(0,.5)): bunga(cx,cy,.125)
simpan_cat(im,D_+'marlota.jpg',aus=.25)
Z.bahan('rantai','baja','besi','besi_tempa','kuningan','emas','perak','linen','linen_putih','kulit_sabuk','tali_kulit','kulit_sarung','sol','gagang','tepi_sepatu','gading','tali_pegangan','rambut_kepala',marlota=dict(jenis='ubin',peta='marlota.jpg',kasar=.92),galon='pita #8f8a3c',lining='sutra #c9b06a',imama='linen #d8ccb2',qamis='linen #d2c8b2',tepi_kulit='kulit #7e3c1a',sepatu_kulit='kulit #a8562a',tahali='kulit #8c2a22',emas_helm='logam #c99a45',email_hijau='polos #1f6b45',email_merah='polos #8c2620',email_putih='polos #e8e4d6',email_biru='polos #2a4a7a',adarga='kulit #7a3323',adarga_tepi='kulit #51241a',sulam='polos #c9a25a',rumbai='polos #8c2a22',sarung_m='kulit #5a2a20')
Z.celana('celana','linen_putih',bawah=-1.500,prof=((-.72,.006),(-.95,.014),(-1.15,.014),(-1.35,.008),(-1.44,.0025),(-1.50,.0008)),lipat=.0050)
Z.sepatu('sepatu','sepatu_kulit',tinggi=.120,lancip=.008,naik=.0,tepi='tepi_kulit',tepi_w=.009)
Z.baju('qamis','qamis',hem=-1.235,lengan=ALL-.014,tebal=.0052,longgar=.004,lengan_prof=[(0,.004),(.30,.010),(ALL-.05,.010),(ALL,.003)],kibar=.044,lipat=.016,nl=15,leher=-.108,ikat=-.600,cekik=.004,n=16000)
Z.baju('rantai','rantai',hem=-.900,lengan=.260,tebal=.0040,longgar=.003,lengan_prof=[(0,.003),(.26,.008)],kibar=.016,lipat=.006,nl=11,leher=-.116,ikat=-.600,cekik=.006,n=13000)
Z.mulut=True
Z.baju('marlota','marlota',hem=-1.120,lengan=.370,tebal=.0060,longgar=.008,lengan_prof=[(0,.008),(.15,.016),(.37,.034)],kibar=.072,lipat=.018,nl=9,leher=-.128,dekolte=.16,buka='tengah',ikat=-.604,cekik=.006,tepi='galon',tepi_w=.0085,tepi_di=('leher','hem','lengan','buka'),kerut=.0008,n=25000)
Z.mulut=False; Z.peta_kain(['marlota__marlota'],.200)
F=Z.muka_badan(1)
for y0 in(-.300,-.400,-.500):      # tiga penutup pita bersimpul
    for sg in(1,-1): x=np.linspace(.002,.046,9); K.pipa('marlota__galon',F(sg*x,0*x+y0,.0030),.0024,ns=6); K.bola('marlota__galon',F(np.array([sg*.048]),np.array([y0]),.003)[0],.0046,(1,1,1),1)
    K.bola('marlota__emas',F(np.array([0.]),np.array([y0]),.0055)[0],.0052,(1,1,1),2)
for sg in(1,-1):      # dua belahan saku tegak berpinggir pucat
    y=np.linspace(-.665,-.770,13); x=sg*(.100+.10*(-.665-y)); K.isi('marlota__galon',[Sj.pita(F(x,y,.0020),np.repeat([[1.,0,0]],13,0),.0014,.0040)])
Z.sabuk('sabuk','tahali',y=-.606,w=.0140,logam='emas',ujung=.16,keping=9)
Z.rambut(janggut=True)
Z.tudung('imama','imama',rb=.150,atas=None,pusat=-.150,muka=((0,-.016),(.057,.069)),tebal=.0060,jarak=.0055,n=14000,lipat=.004)
janggut_=lambda v:((v[:,0]/.054)**2+((v[:,1]+.016)/.066)**2<1)&(v[:,2]>.02); Z.K.Z['janggut__rambut']=[potong_(m,janggut_(np.asarray(m[0]))[np.asarray(m[2])].all(1))[0] for m in Z.K.Z['janggut__rambut']]      # janggut di balik kain serban dibuang
# helm berlapis emas: kubah bermusuk, dua lengkung di atas mata, leher pendek, deret bola, pelat sisi, bunga enamel
H=Helm(Z,AX=.1080,AF=.1290,AB=.1310,Yb=.030,Yt=.190,pang=2.1,condong=.02,profil=[(0,1),(.15,.99),(.34,.93),(.52,.81),(.70,.60),(.84,.37),(.94,.18),(1,.02)]); H.kubah('emas_helm',gulung=0,nu=97,nv=25); H.rusuk_puncak('emas_helm',x=0.,r=.0034)
H.dinding_garis('emas_helm',[(180,.086),(160,.086),(138,.084),(115,.080),(95,.078),(78,.076),(66,.072),(60,.066),(54,.040),(46,.020),(34,.012),(22,.014),(11,.024),(4,.033),(0,.035)],lu=lambda t,d:.020*np.clip((d-.045)/.040,0,1)**1.5*ss((q_(t)-112)/40)-.004*np.sin(np.clip(d/.08,0,1)*np.pi)*ss((q_(t)-70)/40),rr=.0019)
g,Fd=H.Gd; L=np.r_[0,np.cumsum(np.hypot(*np.diff(g,axis=0).T))]; q=H.tahap('bola',34,[0,-.03,.09])
for s_ in np.arange(.012,L[-1],.0315):
    a,y=np.interp(s_,L,g[:,0]),np.interp(s_,L,g[:,1])
    for sg in((1,-1) if abs(a)>.006 and abs(a)<np.pi*RH-.006 else (1,)): p=Fd(np.array([sg*a]),np.array([y+.0085]),.0030)[0]; K.bola(f'{q}__emas_helm',p,.0066,(1,1,1),1)
bunga_email(H,[(28,.42,8,.030),(-28,.42,8,.030),(97,.46,9,.031),(-97,.46,9,.031),(155,.44,10,.032),(-155,.44,10,.032)])
email_tunggal(H,[(0,.06),(9,.16),(-9,.16)]+[(sg*a,f) for sg in(1,-1) for a,f in((18,.72),(62,.15),(62,.40),(128,.20),(60,.66),(125,.74))])
# pelat sisi kecil berpaku
q=H.tahap('pelipis',32,[0,0,.10])
for sg in(1,-1):
    a0=sg*W(84)*RH; gp=[(a0+x*sg,y) for x,y in((-.020,-.072),(.022,-.074),(.022,-.030),(.014,-.010),(.0,.000),(-.014,-.010),(-.020,-.030))]; lembar_garis(K,f'{q}__emas_helm',lambda a,y,o=0.:Fd(a,y,np.asarray(o)+.0026),gp,.0014,lambda Q:(Q-[0,0,Z.CZ])*[1,0,1],rim=True,rr=.0012,h=.006); K.bola(f'{q}__emas_helm',Fd(np.array([a0]),np.array([-.006]),.0062)[0],.0052,(1,1,1),2)
    for y,b in((-.026,'email_hijau'),(-.044,'email_merah'),(-.060,'email_hijau')): p=Fd(np.array([a0]),np.array([y]),.0044)[0]; n_=u_((Fd(np.array([a0]),np.array([y]),.01)-Fd(np.array([a0]),np.array([y]),0.)))[0]; email_bulat(K,q,p,n_,.0068,b)
H.tali_dagu('tali_kulit')
# pedang jineta dengan sarungnya di tali selempang (tahali)
LB=.79; lb=[(0,.0225),(.5,.0215),(.86,.0195),(.96,.0120),(1,.0006)]; KP=Kaku(); g=sarung_pedang(KP,LB,lb,kulit='sarung_m',logam='emas',gelang=(.10,.24),nm='jineta',ujung=.095,mulut=.055,gelang_h=.013)
for s_ in np.linspace(.18,.84,12):      # sulaman anyam geometris di sarung
    if abs(s_*LB-.24)<.02: continue
    for z in(1,-1): e=np.linspace(0,2*np.pi,9); KP.pipa('jineta__sulam',np.stack([.011*np.cos(e)*np.where(np.arange(9)%2,1,.55),.02+s_*LB+.017*np.sin(e)*np.where(np.arange(9)%2,1,.55),0*e+z*.0082],1),.0007,ns=4)
def roset_tali(FH,z):
    F_,lu,o=FH
    for p in np.linspace(.20,.90,7): c=F_(np.array([[p,0.]]))[0]; n_=u_(lu(c[None]))[0]; K.bola('jineta__emas',c+n_*(o+.001),.0105,tuple(1-.72*np.abs(n_)),2); K.bola('jineta__emas',c+n_*(o+.0045),.0036,(1,1,1),1)
Z.telamon(KP,g,bahan='tahali',sisi=1,w=.0120,pit=(50,58),lengan_=False,hias=roset_tali)
T=Kaku(); pedang_jineta(T,'jineta',LB,lb)
S=Kaku(); D,B_=adarga(S)
Z.ikut=dict(janggut='imama')
Z.selesai(['celana','sepatu','qamis','rantai','marlota','sabuk','imama','helm','jineta','perisai'],'helm',kanan=dict(K=T,grup='jineta',nama='jineta',r=.0140,titik=(-.36,-.60,.25),poros=(-.20,1.,.42),mata=(0,-.4,1.)),perisai=dict(K=S,dalam=D,belakang=B_,HZ=[0,0,-.066],r=.0095,hadap=42))
