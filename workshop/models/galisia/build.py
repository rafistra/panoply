# Prajurit Galisia-Volhynia sekitar 1252: helm Dorohobuzh dan zirah lempeng menurut bengkel Gomel
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/eastern/kit.py').read(),'eastern/kit.py','exec'))
Z=Zirah('galisia'); K=Z.K
Z.bahan('rantai_gelap','besi','besi_gelap','besi_tempa','linen','kulit_sabuk','tali_kulit','sol','papan','tepi_perisai','tali_pegangan','gagang','kulit','kayu_tombak','tepi_sepatu','rambut_kepala',kulit_bot='kulit #41502f',wol_celana='wol #4d463a',berlapis='kapitan #7a2f2a',kulit_sarung='kulit #231d1c',tali_zirah='kulit #8a5a36',muka='kulit #8a2a22')
Z.celana('celana','wol_celana',bawah=-1.40,prof=((-.72,.008),(-.95,.014),(-1.10,.012),(-1.22,.006),(-1.40,.002)))
Z.sepatu('bot','kulit_bot',tinggi=.290,tepi='tepi_sepatu',longgar=.002)
Z.baju('berlapis','berlapis',hem=-1.13,lengan=ALL-.014,tebal=.0080,longgar=.002,lengan_prof=[(0,.003),(.25,.004),(.42,.003),(ALL,.0015)],kibar=.036,lipat=.008,leher=-.110,ikat=-.590,belah=[('belakang',-.82),('depan',-.82)])
cel=lambda q:(np.abs(q[:,0])<.014+.05*np.clip((-.70-q[:,1])/.38,0,1))&(q[:,1]<-.70)
Z.badan_lempeng('zirah','besi',-1.085,-.225,w=.0200,h=.068,step=.0560,jenis='lamelar',teb=.0012,celah=cel,tali='tali_zirah',cembung=.0016,lengan_batas=.150,nt=3)
Z.tali_bahu('zirah','tali_zirah',x=.098,y0=-.290,lebar=.018); Z.tambah_medan(('zirah__besi',))
Z.lengan_lempeng('bahu','besi',s0=-.040,s1=.235,w=.0200,h=.064,step=.0500,jenis='lamelar',setengah=98,tali='tali_zirah',nt=3)
Z.pelindung_lengan('lengan','besi',x0=-.030,sudut=104,siku=.030,tali='tali_kulit',tepi=.0016,dalam='besi',relief=lambda a,x:.0030*np.exp(-(a/.07)**2)+.010*np.clip((x-.19)/.05,0,1)**2)
Z.sabuk('sabuk','kulit_sabuk',y=-.598,w=.0130,logam='besi_tempa',ujung=.18)
Z.rambut(janggut=True)
def segi(t,f): k=ss((f-.44)/.10); m=np.mod(t,np.pi/3)-np.pi/6; return -(.115*np.clip(1.05-f,0,1)*1.25)*(1-np.cos(np.pi/6)/np.cos(m))*-k*.9
H=Helm(Z,AX=.1010,AF=.1200,AB=.1220,Yb=.022,Yt=.214,profil=[(0,1),(.12,.995),(.26,.965),(.37,.885),(.43,.80),(.62,.54),(.82,.255),(1,.035)],relief=segi)
H.kubah('besi_gelap',nu=121,nv=41); H.pita_tegak('besi_gelap',sudut=(60,-60,180),w0=.0075,w1=.0045,f0=.0,f1=.95,teb=.0011,nm='sambungan',paku_='besi_tempa',jarak=.030); H.pita_datar('besi_gelap',0,.05,teb=.0010,nm='tepi')
H.puncak('besi',((0,.010),(.006,.0075),(.014,.0050),(.032,.0045),(.036,.0090),(.042,.0110),(.048,.0090),(.052,.0045),(.066,.0038),(.069,.0060),(.073,.0060),(.077,.0006))); [K.pipa('kabuto_puncak__besi',H(a,np.linspace(.84,.99,6),.0024),.0018,ns=6) for a in np.arange(6)*np.pi/3]
H.pita_busur('besi',-44,44,-.005,.30,nm='lempeng_dahi',teb=.0014,tepi='besi'); H.hidung('besi',w=.0105,panjang=.060,f0=.20,ujung=.85,maju=.014,alis='besi',bentuk=lambda v:np.interp(v,[0,.45,.75,1],[.55,1.,1.15,.45]))
H.tirai('rantai_gelap',rb=.150,mk=.05,buka=54,cincin='besi_tempa')
LB=.80; lb=[(0,.0170),(.4,.0165),(.78,.0150),(.95,.0100),(1,.0005)]
KP=Kaku(); g=sarung_pedang(KP,LB,lb,RC=2.2,logam='besi_tempa',gelang=(.10,.36),nm='sabel',gelang_h=.011,ujung=.060); palang_pedang(KP,'sabel__besi_tempa',.012,L=.046,h=.0055,t=.0070,ujung=1.4); gagang_pedang(KP,'sabel__gagang',w=.0125,t=.0090); bonggol(KP,'sabel__besi_tempa',-.044,'kacang',r=.0135,t=.0075); Z.gantung(KP,g,sisi=1)
T=Kaku(); tombak_lengkap(T,-1.10,1.04,.27,.0125,'tombak',bentuk=((0,.14,.24,.42,.80,1),(.0080,.0088,.0130,.0160,.0100,.0006)),besi='besi')
S=Kaku(); dl,bl,_s=perisai_lengkap(S,'tetes',.50,.76,cekung=.050,atas=.05,tegak=.02,paku_='besi_tempa')
Z.ikut=dict(janggut='helm',bahu='zirah')
Z.selesai(['celana','bot','berlapis','zirah','lengan','sabuk','helm','sabel','tombak','perisai'],'helm',kanan=dict(K=T,grup='tombak',nama='tombak',r=.0125,titik=(-.41,-.52,.215),lantai=-1.112),perisai=dict(K=S,dalam=dl,belakang=bl,HZ=[0,0,-.050],r=.0098))
