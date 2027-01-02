# Pemanah kapal Mary Rose 1545: busur yew 1,98 m, kantong anak panah dengan cakram kulit, pelindung pergelangan, rompi kulit, belati ballock, topi rajut. Semua dari temuan kapal karam.
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/greek/kit.py').read(),'greek/kit.py','exec'))
exec(compile(open('/home/claude/zirah/bengkel/europe/infantry.py').read(),'europe/infantry.py','exec'))
Z=Zirah('maryrose'); K=Z.K
Z.bahan('besi','besi_tempa','kuningan','linen_putih','kulit_sabuk','tali_kulit','kulit_sarung','sol','gagang','kulit_sepatu','tepi_sepatu','tali_busur','bulu_panah','kayu_panah','tanduk','rambut_kepala',hose='wol_halus #3d4a5c',hose_kaki='wol_halus #3d4a5c',madder='wol_halus #a13a2c',jerkin='kulit #7a4e2c',tepi_jerkin='kulit #4f3019',celah_gelap='wol_halus #8f3226',kayu_yew='polos #8a5530',gubal='polos #d9bd86',boxwood='polos #b58a4c',rajut='wol #4b3323',kantong='kulit #8a6238',kulit_cakram='kulit #83552f',bracer='kulit #5c3a22',timah='polos #b9b6ae')
kk=telapak(Z,'celana','hose_kaki')
Z.celana('celana','hose',bawah=-1.560,prof=((-.72,.004),(-.95,.004),(-1.10,.003),(-1.20,.002),(-1.56,.0012)),lipat=.0016)
Z.sepatu('sepatu','kulit_sepatu',tinggi=-.012,lancip=.0,tepi='tepi_sepatu',tepi_w=.004); Z.W['_kaki']=kk; rapatkan_telapak(Z,'celana','hose_kaki',-.012)
Z.baju('kemeja','linen_putih',hem=-.820,lengan=ALL-.004,tebal=.0042,longgar=.003,lengan_prof=[(0,.003),(ALL,.001)],kibar=.006,lipat=.002,leher=-.112,kerah=.020,kerut=.0006,n=14000)
Z.baju('baju','madder',hem=-.800,lengan=ALL-.020,tebal=.0060,longgar=.004,lengan_prof=[(0,.006),(.22,.012),(.34,.010),(ALL-.06,.002),(ALL,.001)],kibar=.012,lipat=.004,leher=-.124,ikat=-.600,cekik=.004,buka='tengah',kerut=.0010)
Z.baju('jerkin','jerkin',hem=-.905,lengan=0,tebal=.0052,longgar=.005,kibar=.044,lipat=.013,nl=10,leher=-.150,leher_lebar=.010,buka='tengah',ikat=-.598,cekik=.007,tepi='tepi_jerkin',tepi_w=.005,tepi_di=('hem','buka'),kerut=.0005)
F=Z.muka_badan(1); G=Z.muka_badan(-1)
L=[(sg*x+sg*.012*(j%2),y,.030,.0016,.0008,sg*24) for sg in(1,-1) for j,y in enumerate(np.arange(-.245,-.545,-.050)) for x in(.040,.072,.104) if not(y<-.40 and x>.09)]
celah_banyak(Z,'jerkin','celah_gelap','tepi_jerkin',F,L,sisi='kiri',nu=7,nv=3,rb=.0007,ob=.0002); celah_banyak(Z,'jerkin','celah_gelap','tepi_jerkin',G,[q for q in L if q[1]<-.28],sisi='kiri',nu=7,nv=3,rb=.0007,ob=.0002)
Z.kancing('jerkin','timah',-.185,-.560,8,r=.0052)
Z.rambut(janggut=True)
Z.sabuk('sabuk','kulit_sabuk',y=-.602,w=.0135,logam='kuningan',ujung=.15)
# kantong anak panah: cakram kulit berlubang di mulut, kantong kain di bawahnya
KA=Kaku(); kantong_panah(KA,'panah',R=.066,L=.55); Z.gantung(KA,[(-.071,.010,0),(-.060,.10,0)],sisi=-1,pit=(80,84,88),yaw=(-8,0,8),zz=(-.262,-.252,-.242),x0=.05)
KP=Kaku(); g=belati_ballock(KP,'belati'); Z.gantung(KP,g,sisi=-1,pit=(70,78),yaw=(-10,0,10),zz=(.05,.07,.09),x0=.04)
LB=.72; lb=[(0,.0190),(.4,.0170),(.8,.0130),(.95,.0080),(1,.0004)]; KS=Kaku(); g=sarung_pedang(KS,LB,lb,logam='besi_tempa',gelang=(.05,.16),nm='pedang'); gagang_pedang(KS,'pedang__gagang',GP=.048); palang_pedang(KS,'pedang__besi_tempa',.010,L=.085,h=.0048,t=.0062,turun=.010); bonggol(KS,'pedang__besi_tempa',-.048,'bola',r=.0190); Z.gantung(KS,g,sisi=1)
# pelindung pergelangan di sisi dalam lengan kiri
T=Z.lengan_tabung(.05,AL2-.01,.0012); K2=Kaku(); xa,xb=.085,AL2-.050; lb_=lambda v:(.90+.10*np.cos(v*1.2))*np.clip(1-np.abs(v)**6,.30,1)**.5
Fb=lambda a,v:T(np.pi-W(18)+W(58)*np.asarray(a)*lb_(np.asarray(v,float)),(xa+xb)/2+(xb-xa)/2*np.asarray(v))
pelat_tepi(K2,'bracer',Fb,0.,T.luar,'bracer',nu=21,nv=21,sudut=(.05,.10),teb=.0030,gulung=.0011,jns_gulung='tepi_sepatu')
for v in(-.62,.62):
    t=np.linspace(np.pi-W(18)+W(50),3*np.pi-W(18)-W(50),33); K2.isi('bracer__tali_kulit',[Sj.pita(T(t,0*t+(xa+xb)/2+(xb-xa)/2*v,.0016),np.repeat(AF2[None],33,0),.0020,.0060)]); q=T(np.array([0.]),np.array([(xa+xb)/2+(xb-xa)/2*v]),.0040)[0]; e=np.linspace(0,2*np.pi,13)[:-1]; n_=u_(T.luar(q[None]))[0]; tg=np.cross(n_,AF2); K2.pipa('bracer__kuningan',q+.0085*(np.cos(e)[:,None]*tg+np.sin(e)[:,None]*AF2),.0013,True,ns=6)
Fm=lambda x,y,o=0.:(lambda x,y,o:T(np.pi-W(18)+x/.040,(xa+xb)/2+y,.0030+o))(*np.broadcast_arrays(np.asarray(x,float),np.asarray(y,float),np.asarray(o,float)))
for r_,n in((.0125,5),(.0070,5)):      # mawar Tudor dicap di kulit
    for i in range(n): a=2*np.pi*i/n+(.63 if r_<.01 else 0); e=np.linspace(0,2*np.pi,13)[:-1]; K2.pipa('bracer__tepi_sepatu',Fm(r_*.72*np.cos(a)+r_*.46*np.cos(e),r_*.72*np.sin(a)+r_*.46*np.sin(e),.0002),.0006,True,ns=4)
K2.bola('bracer__tepi_sepatu',Fm(np.array([0.]),np.array([0.]))[0],.0024)
e=np.linspace(0,2*np.pi,49)[:-1]; K2.pipa('bracer__tepi_sepatu',Fb(.84*np.sign(np.cos(e))*np.abs(np.cos(e))**.5,.86*np.sign(np.sin(e))*np.abs(np.sin(e))**.5)+u_(T.luar(Fb(.84*np.cos(e),.86*np.sin(e))))*.0031,.0006,True,ns=4)
pasang_hasta(Z,K2,'kiri')
# topi rajut: kepala menggembung rata, pinggiran sempit berlapis dua
H=Helm(Z,AX=.1060,AF=.1230,AB=.1290,Yb=.044,Yt=.148,condong=.10,profil=[(0,.97),(.10,1.03),(.26,1.15),(.46,1.16),(.66,1.00),(.82,.72),(.94,.36),(1,.03)],relief=lambda t,f:.0030*np.sin(t*3+1.2)*np.sin(np.clip(f,0,1)*np.pi)-.0040*np.exp(-((f-.72)/.10)**2)*np.cos(t*2+.4))
H.kubah('rajut',teb=.0040,nu=121,nv=41,gulung=0,lapis=None); H.pinggiran('rajut',lebar=lambda t:.034+.004*np.cos(t),turun=lambda t,v:.18*v-.10*v**2,teb=.0050,gulung=.0036)
B=Kaku(); busur_panjang(B); T=Kaku(); anak_panah_mr(T)
Z.ikut=dict(janggut='kemeja')
Z.selesai(['celana','sepatu','kemeja','baju','jerkin','sabuk','helm','bracer','panah','belati','pedang','anak','busur'],'pedang',kanan=dict(K=T,grup='anak',nama='anak panah',r=.0052,titik=(-.40,-.58,.22)),kiri=dict(K=B,grup='busur',nama='busur',r=.0160,titik=(.42,-.600,.25),poros=(.05,1,.06),mata=(1,0,-.25)))
