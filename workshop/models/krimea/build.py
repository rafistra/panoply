# Bangsawan Krimea (murza) sekitar 1600: rantai, kaftan berlapis, helm menurut lukisan Janibek Giray, sarung busur Kremlin
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/eastern/kit.py').read(),'eastern/kit.py','exec'))
Z=Zirah('krimea'); K=Z.K
Z.bahan('rantai','rantai_gelap','besi','besi_gelap','besi_tempa','baja','perak','linen','kulit_sabuk','tali_kulit','sol','gagang','tanduk','urat','tali_busur','bulu_panah','kayu_panah','kayu','tepi_sepatu','bulu','papan','tali_pegangan','tepi_perisai','rambut_kepala',kulit_bot='kulit #8c2b22',wol_celana='wol #38506e',berlapis='kapitan #b98c38',pita_kaftan='pita #7a2a24',jubah_hijau='wol #264a38',emas_sepuh='emas #cf9f45',kulit='kulit #7e2c25',kulit_sarung='kulit #211b1b',anyam_a='pita #cdbd94',anyam_b='pita #93302a',bulu_jambul='bulu #e2dccb')
Z.celana('celana','wol_celana',bawah=-1.42,prof=((-.72,.012),(-.95,.022),(-1.10,.020),(-1.24,.010),(-1.42,.002)))
Z.sepatu('bot','kulit_bot',tinggi=.265,tepi='tepi_sepatu',longgar=.003)
Z.baju('kaftan','berlapis',hem=-1.12,lengan=ALL-.010,tebal=.0085,longgar=.003,lengan_prof=[(0,.004),(.25,.006),(.42,.004),(ALL,.001)],kibar=.042,lipat=.010,leher=-.106,buka='silang',tepi='pita_kaftan',tepi_w=.010,tepi_di=('hem','lengan','buka'),ikat=-.590)
Z.baju('rantai','rantai',hem=-.930,lengan=.290,tebal=.0052,longgar=.003,lengan_prof=[(0,.005),(.22,.007),(.29,.011)],kibar=.032,lipat=.010,leher=-.120,ikat=-.590,belah=[('depan',-.78),('belakang',-.78)],n=25000)
Z.pelindung_lengan('lengan','besi',x0=-.030,sudut=98,siku=.028,tali='tali_kulit',tepi=.0016,dalam='besi',relief=lambda a,x:.0030*np.exp(-(a/.06)**2))
Z.sabuk('sabuk','kulit_sabuk',y=-.594,w=.0130,logam='perak',keping=12,ujung=.18)
Z.jubah('jubah','jubah_hijau',y1=-1.28,bros=None,tepi='bulu',tepi_w=.026,lipat=.014,kembang=.045); Z.cakram_badan('jubah','perak',0,-.178,r=.017,cembung=.006,tepi=.004)
Z.rambut(janggut=True)
sg_=lambda t,f:-.0035*(1-np.cos(np.mod(t,np.pi/6)*12))*.5*ss((f-.20)/.08)*(1-f*.6)
H=Helm(Z,AX=.1020,AF=.1205,AB=.1215,Yb=.024,Yt=.206,profil=[(0,1),(.17,.985),(.36,.905),(.56,.745),(.76,.50),(.91,.24),(1,.045)],relief=sg_); E='emas_sepuh'
H.kubah('besi',nu=109,nv=23); H.pita_datar(E,0,.165,teb=.0012,tepi=E,nm='mahkota',gigi=18,gigi_h=.030); [K.bola('kabuto_mahkota__'+E,H(a,.085,.0026),.0042,(1,1,1),1) for a in np.arange(18)*np.pi/9]
H.puncak(E,((0,.013),(.004,.011),(.010,.0060),(.020,.0050),(.030,.0075),(.044,.0150),(.047,.0155),(.048,.0006)))
q=H.tahap('bulu',8,[0,.10,.06]); b0=H(W(62),.15,.006); K.pipa(f'{q}__{E}',np.array([b0,b0+[.003,.030,.002],b0+[.005,.056,.003]]),[.0050,.0058,.0066],ns=10)
for k in range(5): e_=np.linspace(0,1,12); p=b0+[.005,.050,.003]+np.stack([.012*e_+.020*(k-2)/2*e_,.150*e_-.030*e_**3,-.055*e_**2+.010*(k-2)/2*e_],1); K.isi(f'{q}__bulu_jambul',[Sj.pita(p,np.repeat([[np.cos(k),.1,np.sin(k)]],12,0),.0008,.0100*np.sin(np.pi*np.clip(e_*.9+.08,0,1))**.6+.0004)])
H.tirai('rantai_gelap',rb=.155,mk=.05,buka=52,cincin='besi_tempa')
LB=.79; lb=[(0,.0165),(.4,.0162),(.72,.0160),(.80,.0185),(.94,.0115),(1,.0005)]
KP=Kaku(); g=sarung_pedang(KP,LB,lb,RC=1.30,logam='perak',gelang=(.10,.36),nm='sarung',gelang_h=.012); Z.gantung(KP,g,sisi=1,logam='perak')
T=Kaku(); pedang_tangan(T,'sabel',LB,lb,logam='baja',hias='perak',RC=1.30,jenis='satu',palang=.052,GP=.048,bong='kacang',br=.0145,bt=.0085)
KB=Kaku(); g=wadah_busur(KB,L=.50,w0=.100,t=.020,lengkung=.035,hias='perak'); Z.gantung(KB,g,sisi=1,pit=(28,34,40),yaw=(-6,0,6),zz=(-.10,-.07,-.04),tali_w=.0060)
KW=Kaku(); g=tabung_panah(KW,L=.58,w0=.046,w1=.070); Z.gantung(KW,g,sisi=-1,pit=(44,50,56),yaw=(-6,0,6),zz=(-.03,0,.03),tali_w=.0060)
S=Kaku(); dl,bl,_z=kalkan(S,.300,.062,pola=lambda i:'anyam_b' if i%6 in(4,5) else 'anyam_a',langkah=.0100)
Z.ikut=dict(janggut='helm')
Z.selesai(['celana','bot','kaftan','rantai','lengan','sabuk','jubah','helm','sarung','wadah','panah','sabel','perisai'],'helm',kanan=dict(K=T,grup='sabel',nama='sabel',r=.0130,titik=(-.36,-.60,.25),poros=(-.20,1.,.42),mata=(0,-.4,1.)),perisai=dict(K=S,dalam=dl,belakang=bl,HZ=[0,0,-.046],r=.0098))
