# Penunggang kuda bangsawan Moskwa sekitar 1550: bakhterets, shishak menurut helm Ivan (Stockholm), saadak
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/eastern/kit.py').read(),'eastern/kit.py','exec'))
Z=Zirah('moskwa'); K=Z.K
Z.bahan('rantai','rantai_gelap','baja','besi','besi_gelap','besi_tempa','perak','linen','kulit_sabuk','tali_kulit','sol','gagang','tanduk','urat','tali_busur','bulu_panah','kayu_panah','kayu','rambut_kepala','tepi_sepatu',kulit_bot='kulit #7c2a22',wol_celana='wol #54402e',kaftan='sutra #2f5b46',pita_emas='pita #c79d48',emas_sepuh='emas #cf9f45',lempeng='logam #a3a5a8',kulit='kulit #7e2c25',kulit_sarung='kulit #3a2120')
Z.celana('celana','wol_celana',bawah=-1.40,prof=((-.72,.010),(-.95,.018),(-1.10,.016),(-1.22,.008),(-1.40,.002)))
Z.sepatu('bot','kulit_bot',tinggi=.295,tepi='tepi_sepatu',longgar=.003)
Z.baju('kaftan','kaftan',hem=-1.17,lengan=ALL-.010,tebal=.0066,longgar=.003,lengan_prof=[(0,.004),(.25,.005),(.42,.003),(ALL,.001)],kibar=.046,lipat=.024,leher=-.104,ikat=-.590,tepi='pita_emas',tepi_w=.012,tepi_di=('hem','lengan'),belah=[('depan',-.78)])
Z.baju('rantai','rantai',hem=-.930,lengan=.300,tebal=.0052,longgar=.003,lengan_prof=[(0,.005),(.22,.007),(.30,.011)],kibar=.032,lipat=.010,leher=-.120,ikat=-.590,belah=[('depan',-.78),('belakang',-.78)],n=25000)
Z.badan_lempeng('zirah','lempeng',-.800,-.205,w=.0560,h=.0250,step=.0165,jenis='lamelar',teb=.0011,cembung=.0004,lengan_batas=.150,nt=3,na=3); Z.tali_bahu('zirah','kulit_sabuk',x=.092,y0=-.262,lebar=.022,logam='besi_tempa'); Z.tambah_medan(('zirah__lempeng',))
Z.sabuk('sabuk','kulit_sabuk',y=-.598,w=.0130,logam='perak',keping=12,jns_keping='kotak',ujung=.18)
Z.rambut(janggut=True)
H=Helm(Z,AX=.1030,AF=.1215,AB=.1230,Yb=.022,Yt=.262,profil=[(0,1),(.10,1.0),(.20,.985),(.29,.93),(.38,.82),(.50,.63),(.64,.42),(.80,.225),(.92,.110),(1,.050)]); E='emas_sepuh'
H.kubah('besi',nv=41); H.pita_datar('besi',0,.155,teb=.0010,tepi=E,nm='dahi'); H.pita_datar('besi',.185,.275,teb=.0010,tepi=E,nm='tulisan',urut=19); e=np.linspace(-np.pi,np.pi,289); H.pita_datar(E,-.012,.018,teb=.0016,nm='lis',urut=21,mutiara=None); q=H.tahap('lis',21,[0,.05,.03]); [K.bola(f'{q}__{E}',H(a,.004,.0026),.0028,(1,1,1),1) for a in np.linspace(0,2*np.pi,37)[:-1]]
for k in(0,np.pi): K.pipa('kabuto_dahi__'+E,H(e[:-1:2],.080+.040*np.sin(e[:-1:2]*16+k),.0026),.0012,True,ns=5)
for i in range(32): K.bola('kabuto_dahi__'+E,H((i+.5)*np.pi/16,.080,.0022),.0030,(1,1,1),1)
rg=np.random.default_rng(8)
for i in range(44): a=(i+.5)*2*np.pi/44; R_=float(H.Re(a)*H.r_(.23)); bx=[[(-.8,0),(-.8,1),(.3,1)],[(-.5,1),(-.5,0),(.6,0),(.6,1)],[(0,0),(0,1),(.7,.5)],[(-.7,.2),(0,0),(.6,.3),(.2,.9)]][rg.integers(4)]; K.pipa('kabuto_tulisan__'+E,H(a+np.array([x for x,_ in bx])*.0052/R_,.200+np.array([y for _,y in bx])*.058,.0026),.0010,ns=4)
for i in range(8):
    a=i*np.pi/4; f=np.linspace(.30,.86,16); w=np.pi/8*.98
    if i%2==0:
        for sg in(1,-1): K.pipa('kabuto_kubah__'+E,H(a+sg*w*np.ones(16),f,.0012),.0013,ns=5); K.pipa('kabuto_kubah__'+E,H(a+sg*w*.62*np.sin((f-.30)/.56*np.pi*3.5)*(1-.3*(f-.3)),f,.0012),.0011,ns=5)
H.pita_datar(E,.86,.92,teb=.0010,nm='leher',urut=16); H.puncak(E,((-.004,.0085),(.0,.0080),(.010,.0060),(.060,.0038),(.064,.0060),(.070,.0084),(.076,.0084),(.082,.0060),(.086,.0034),(.096,.0006)))
H.tirai('rantai_gelap',rb=.152,mk=.05,buka=56,cincin='besi_tempa')
LB=.78; lb=[(0,.0165),(.4,.0162),(.72,.0160),(.80,.0180),(.94,.0115),(1,.0005)]
KP=Kaku(); g=sarung_pedang(KP,LB,lb,RC=1.45,logam='perak',gelang=(.10,.36),nm='sarung',gelang_h=.012); Z.gantung(KP,g,sisi=1,logam='perak')
T=Kaku(); pedang_tangan(T,'sabel',LB,lb,logam='baja',hias='besi_tempa',RC=1.45,jenis='satu',palang=.055,GP=.048,bong='kacang',br=.0145,bt=.0085)
KB=Kaku(); g=wadah_busur(KB,L=.50,w0=.100,t=.020,lengkung=.035,hias='perak'); Z.gantung(KB,g,sisi=-1,pit=(46,54,62),yaw=(-6,0,6),zz=(-.04,-.01,.02),tali_w=.0060)
Z.ikut=dict(janggut='helm')
Z.selesai(['celana','bot','kaftan','rantai','zirah','sabuk','helm','sarung','wadah','sabel'],'helm',kanan=dict(K=T,grup='sabel',nama='sabel',r=.0130,titik=(-.36,-.60,.25),poros=(-.20,1.,.42),mata=(0,-.4,1.)))
