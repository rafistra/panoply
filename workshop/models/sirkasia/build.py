# Bangsawan Sirkasia sekitar 1830 menurut perlengkapan Livrustkammaren 7125_LRK
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/eastern/kit.py').read(),'eastern/kit.py','exec'))
Z=Zirah('sirkasia'); K=Z.K
Z.bahan('rantai','rantai_gelap','baja','besi','besi_tempa','linen','sol','kayu','gading','rambut_kepala',empuk='linen #26332b',wol_celana='wol #2f4468',legging='wol_halus #1d1b1e',merah='wol_halus #a02a2a',perak='perak #cfccc4',pita_perak='pita #b9b6ab',kulit_merah='kulit #8f2a25',kulit_coklat='kulit #6b4327',emas_sepuh='emas #cf9f45',sutra_kuning='sutra #c79d48',tali_hijau='kulit #3e5a3a',kulit_hijau='kulit #3c5a40',kulit_hitam='kulit #1d1a1b',laras=dict(jenis='polos',warna='#55565b',logam=1,kasar=.42))
Z.celana('celana','wol_celana',bawah=-1.30,prof=((-.72,.014),(-.95,.030),(-1.08,.032),(-1.16,.016),(-1.30,.003)),gombrong=.004)
Z.selubung_kaki('legging','legging',-1.190); Z.sepatu('sepatu','kulit_merah',tinggi=.045,tepi='emas_sepuh',tepi_w=.004)
Z.pelindung_kaki('pita','kulit_merah',y0=-1.168,y1=-1.212,sudut=178,teb=.0020,lebih=.0022,tepi=.0016,jns_tepi='perak',nu=41,nv=5)
Z.baju('empuk','empuk',hem=-1.06,lengan=ALL-.014,tebal=.0066,longgar=.002,lengan_prof=[(0,.003),(.25,.004),(.42,.002),(ALL,.001)],kibar=.036,lipat=.012,leher=-.110,dekolte=.28,ikat=-.590,belah=[('depan',-.80)])
Z.baju('rantai','rantai',hem=-1.005,lengan=.345,tebal=.0048,longgar=.001,lengan_prof=[(0,.003),(.22,.005),(.345,.009)],kibar=.036,lipat=.010,leher=-.116,ikat=-.590,belah=[('depan',-.80),('belakang',-.82)],n=26000)
Z.baju('mantel','merah',hem=-.965,lengan=.215,tebal=.0060,longgar=.003,lengan_prof=[(0,.004),(.215,.016)],kibar=.046,lipat=.018,leher=-.112,dekolte=.36,leher_lebar=.004,buka='tengah',ikat=-.590,tepi='pita_perak',tepi_w=.009,tepi_di=('hem','lengan','buka','leher'),belah=[('depan',-.60)])
U=np.minimum(Z.B,.2)
for sg in(1,-1):
    xs=sg*(.030+.0105*np.arange(8)); d=np.repeat([[sg*.30,0,1.]],8,0); d=u_(d); c=np.stack([xs*.55,0*xs-.318,0*xs+Z.CZ],1); R=N.gaussian_filter1d(radius(U,Z.lo,Z.h,c,d,.30),1.,mode='nearest'); p=c+d*(R+.0052)[:,None]
    for i in range(8): K.pipa('mantel__kulit_coklat',p[i]+np.array([[0,-.040+.006*abs(i-3.5)**1.0*.6,-.001],[0,.022,0]]),.0062,ns=8); K.pipa('mantel__gading',p[i]+np.array([[0,.022,0],[0,.040,0]]),.0046,ns=7)
    K.isi('mantel__pita_perak',[Sj.pita(p+d*.0062+[0,y,0],np.repeat([[0,1.,0]],8,0),.0014,.0036) for y in(.014,-.016)])
Z.pelindung_lengan('lengan','baja',x0=-.035,sudut=98,siku=.028,tali='tali_hijau',tepi=.0018,dalam='baja',relief=lambda a,x:.0014*np.cos((x-np.abs(a)*.09)*330)*np.clip(1-(np.abs(a)/.9)**6,0,1)+.0022*np.exp(-(a/.03)**2))
Z.sarung_tangan('sarungtangan','sutra_kuning',tebal=.0022,lengan=.02); Z.sarung_tangan('sarungtangan','rantai_gelap',tebal=.0034,lengan=-.0) if False else None
Z.sabuk('sabuk','kulit_merah',y=-.592,w=.0160,logam='baja',keping=10,ujung=.16)
Z.rambut(janggut=True)
H=Helm(Z,AX=.0990,AF=.1160,AB=.1180,Yb=.052,Yt=.176,profil=[(0,1),(.16,.97),(.36,.865),(.56,.69),(.76,.44),(.91,.20),(1,.045)]); E='emas_sepuh'
H.kubah('baja',lapis='merah'); H.pita_datar(E,0,.26,teb=.0012,tepi=E); H.pita_tegak(E,4,.0085,.0040,.24,.97,teb=.0010,nm='pita'); a=np.linspace(-np.pi,np.pi,181)[:-1]; [K.pipa('kabuto_dahi__besi_tempa',H(a,.13+.07*np.sin(a*16+k),.0028),.0009,True,ns=4) for k in(0,np.pi)]
H.puncak(E,((0,.011),(.004,.009),(.009,.0060),(.014,.0078),(.019,.0060),(.022,.0006))); q=H.tahap('juntai',6,[0,.14,0]); e=np.linspace(0,1,14)
for k in range(5): a=W(150+k*16); p=np.array([0,H.ya+.014,H.za])+np.stack([np.sin(a)*(.030*e**.7+.045*e),.016*np.sin(np.pi*e)-.075*e**2,np.cos(a)*(.030*e**.7+.060*e)],1); K.isi(f'{q}__merah',[Sj.pita(p,np.repeat([[np.cos(a),0,-np.sin(a)]],14,0),.0018,.0055+.0060*e)]); K.isi(f'{q}__perak',[Sj.pita(p[-3:]+[0,.0006,0],np.repeat([[np.cos(a),0,-np.sin(a)]],3,0),.0024,.0120)])
H.tirai('rantai_gelap',rb=.158,mk=.04,buka=46,cincin='besi_tempa',n=15000)
KD=Kaku(); g=sarung_pedang(KD,.255,[(0,.0165),(.75,.0135),(.95,.0080),(1,.0006)],kulit='kulit_hijau',logam='perak',gelang=(.03,.11),nm='belati',ujung=.050,mulut=.020,gelang_h=.008,tt=.0070); gagang_pedang(KD,'belati__gading',GP=.050,w=.0105,t=.0085,lilit=0); KD.loft('belati__gading',[-.092,-.088,-.060,-.048],0.,[.014,.0175,.0120,.0100],[.008,.0095,.0085,.0085],nj=16)
pb=Z.Sb(W(-4),0.,.004); nb_=u_(pb*[1,0,1]-[0,0,Z.CZ]); th=W(24); yd=-np.array([np.sin(th),np.cos(th),0]); yd=u_(yd-nb_*(yd@nb_)); R_=np.stack([np.cross(yd,nb_),yd,nb_],1); q0=pb+nb_*.0125-yd*.045+np.array([.0,0,0]); [K.tambah(n,(np.asarray(m[0])@R_.T+q0,np.asarray(m[1])@R_.T)+tuple(m[2:])) for n,m in KD.hasil().items()]
LB=.79; lb=[(0,.0185),(.5,.0182),(.85,.0170),(.95,.0110),(1,.0005)]
KP=Kaku(); g=sarung_pedang(KP,LB,lb,RC=2.60,kulit='kulit_hitam',logam='perak',gelang=(.10,.34),nm='shashka',gelang_h=.014,ujung=.085); gagang_pedang(KP,'shashka__perak',GP=.050,w=.0125,t=.0095,lilit=0); e=np.linspace(0,1,9); KP.pipa('shashka__perak',np.stack([-.004+.020*e**1.6,-.046-.046*e+.010*e**3,0*e],1),np.interp(e,[0,.5,.8,1],[.0120,.0150,.0140,.0050]),ns=10); Z.gantung(KP,g,sisi=1,logam='perak')
T=Kaku(); YT=.97-1.42; 
T.loft('senapan__kayu',np.array([-1.11,-1.105,-1.06,-.95,-.86,-.80,-.72,-.40,.10]),np.array([.030,.030,.027,.018,.008,.002,0,0,0]),np.array([.030,.032,.030,.024,.0165,.0160,.0155,.0135,.0110]),np.array([.0145,.0155,.0160,.0160,.0150,.0155,.0150,.0130,.0105]),nj=16,pang=2.6); tongkat(T,'senapan',-.79,.31,.0098,.0082,bahan='laras'); [V.__setitem__(slice(None),V) for V in []]
[bubut(T,'senapan__perak',[y-.006,y-.0055,y+.0055,y+.006],[.0130,.0172-.004*(y+.5),.0172-.004*(y+.5),.0130],18) for y in(-.45,-.20,.06)]; T.loft('senapan__besi_tempa',[-.84,-.835,-.755,-.750],0.,[.005,.010,.010,.005],[.0185,.0190,.0190,.0185],nj=12,pang=3.); T.pipa('senapan__besi_tempa',np.array([[-.004,-.800,.018],[-.020,-.785,.020],[-.026,-.765,.020],[-.016,-.752,.020]]),[.0045,.0042,.0040,.0034],ns=7); T.pipa('senapan__besi_tempa',np.array([[.0145,-.865,0],[.030,-.850,0],[.032,-.820,0],[.0155,-.800,0]]),.0020,ns=6); T.pipa('senapan__kulit_coklat',np.array([[.016,-.93,0],[.036,-.70,.004],[.040,-.45,.006],[.030,-.25,.004],[.0130,-.20,0]]),.0034,ns=5)
Z.ikut=dict(janggut='helm')
Z.selesai(['celana','legging','sepatu','pita','empuk','rantai','mantel','lengan','sarungtangan','sabuk','belati','helm','shashka','senapan'],'helm',kanan=dict(K=T,grup='senapan',nama='senapan',r=.0135,titik=(-.40,-.56,.215),lantai=-1.112,mata=(.2,0,1.)))
