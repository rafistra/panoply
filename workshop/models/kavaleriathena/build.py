# Penunggang kuda Athena sekitar 365 SM menurut saran Xenophon: helm Boiotia, zirah berotot, kerah, pelindung lengan kiri
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/greek/kit.py').read(),'greek/kit.py','exec'))
Z=Zirah('kavaleriathena'); K=Z.K
Z.bahan('besi','besi_tempa','perunggu','perunggu_terang','linen','kulit_sabuk','tali_kulit','kulit_sarung','sol','kayu_tombak','gading','tepi_sepatu','gagang',kulit_bot='kulit #6a4326',gading_wol='wol_halus #e2d8c0',putih='kulit #ded3ba',merah='pita #96302a',jubah_='wol_halus #6f3a34',garis_jubah='pita #d2b672',kayu_kornel='polos #84502e')
Z.sepatu('bot','kulit_bot',tinggi=.290,tepi='tepi_sepatu',longgar=.002)
for sg in(1,-1):
    T_,L_=Z.tungkai(-1.290,-1.540,.0060); 
    for i in range(9): x=.012+i*.025; a=np.linspace(-.30,.30,9); K.pipa('bot__tali_kulit',T_(a,x+.016*(a/.30)*(1 if i%2 else -1))*[sg,1,1],.0019,ns=5)
Z.baju('tunik','gading_wol',hem=-.985,leher=-.135,lengan=.18,longgar=.004,lengan_prof=[(0,.005),(.18,.014)],kibar=.044,lipat=.026,ikat=-.60)
otot_perunggu(Z,ptera='putih',panjang=.180,n=24,tepi_ptera='merah',turun=.050,ptera_bahu=True)
Z.gorget('leher','perunggu_terang',y0=-.100,y1=-.165,sisi=174,ruang=.004,tepi='perunggu_terang',runcing=.75,kerah=.006); Z.lapis_dari('leher','zirah')
Z.gelang_lengan('lengan','perunggu_terang',.015,ALL-.018,21,teb=.0012,naik=.0032,kembang=.006); Z.satu_sisi('lengan',1)
K2=Kaku(); f_,_=Z.jalan_lengan(); p0=f_(ALL+.045); t_=u_(f_(ALL+.045,1))
n0='lengan'; J0={k:v for k,v in Z.J.items() if k.startswith('lengan')}; W0={k:Z.W[k] for k in J0}; [Z.J.pop(k) for k in J0]; [Z.W.pop(k) for k in J0]
Z.pelindung_lengan('lengan','perunggu',x0=.020,sudut=140,tali='tali_kulit',tepi=.0016,relief=lambda a,x:.0022*np.exp(-(a/.10)**2)); Z.satu_sisi('lengan',-1)
for k,v in J0.items(): Z.J[k]=v if k not in Z.J else sambung([Z.J[k][:4],v[:4]]); Z.W[k]=W0[k] if k not in Z.W else np.concatenate([Z.W[k],W0[k]])
H=Helm(Z,AX=.0990,AF=.1180,AB=.1220,Yb=.055,Yt=.180,pang=2.1,profil=[(0,1),(.20,.985),(.42,.905),(.62,.77),(.80,.56),(.92,.34),(1,.03)],relief=lambda t,f:-.0016*np.exp(-((f-.07)/.022)**2)); H.kubah('perunggu_terang',gulung=0)
lb=halus_sudut([0,35,62,78,95,112,140,180],[.046,.050,.058,.070,.052,.072,.066,.062]); tr=halus_sudut([0,35,62,78,95,112,140,180],[.22,.28,.62,1.15,.72,1.30,.92,.80]); H.pinggiran('perunggu_terang',lebar=lb,turun=lambda t,v:tr(t)*v*(1-.15*v),nu=181,nv=15)
LB=.46; KP=Kaku(); g=sarung_pedang(KP,LB,[(0,.0200),(.45,.0230),(.72,.0290),(.90,.0240),(1,.0060)],RC=-.75,logam='perunggu',gelang=(.05,),nm='pedang',gelang_h=.008,ujung=.030); gagang_burung(KP,'pedang'); Z.telamon(KP,g,w=.0090)
B0,L0=s_B(Z); Z.lapis_dari('pedang__tali','lengan'); Z.jubah_mulus('jubah','jubah_',y1=-1.14,geser=-50,lebar=60.,bros='perunggu_terang',lipat=.016,tepi='garis_jubah',tepi_w=.022,halangan=('pedang__',))
T=Kaku()
for dx,dz,yo in((-.0085,0,.0),(.0085,.002,-.06)): q=Kaku(); tombak_lengkap(q,-.80+yo,.68+yo,.16,.0082,'lembing',besi='besi',kayu='kayu_kornel',bentuk=((0,.16,.28,.46,.80,1),(.0064,.0068,.0120,.0145,.0085,.0006))); [T.tambah(n_.replace('tombak__','lembing__'),(np.asarray(m[0])+[dx,0,dz],)+tuple(m[1:])) for n_,m in q.hasil().items()]
Z.selesai(['bot','tunik','zirah','leher','lengan','helm','pedang','jubah','lembing'],'jubah',kanan=dict(K=T,grup='lembing',nama='dua lembing',r=.0145,titik=(-.42,-.54,.235)))
