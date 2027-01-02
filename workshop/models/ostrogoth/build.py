# Perwira zaman Ostrogoth sekitar 500: helm spangenhelm enam bagian dari Vid, baju rantai Gammertingen, spatha, tombak, perisai bundar
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/eastern/kit.py').read(),'eastern/kit.py','exec'))
Z=Zirah('ostrogoth'); K=Z.K
Z.bahan('rantai_gelap','baja','besi','besi_gelap','linen','kulit_sabuk','tali_kulit','kulit_sarung','kulit_sepatu','tepi_sepatu','sol','kayu_tombak','papan','tepi_perisai','tali_pegangan','gagang','emas','kulit_muda','rambut_kepala',perak_lembar='logam_kilap #d2d0c8',emas_sepuh='perunggu #d0a24a',garnet='polos #6e1414',wol_tunik='wol #6f2420',pita_tenun='pita #c6a252',wol_celana='wol #5a4632',wol_lilitan='wol #86694a',muka='wol #2f4a3c')
Z.celana('celana','wol_celana',bawah=-1.48,prof=((-.72,.008),(-.95,.012),(-1.10,.010),(-1.19,.004),(-1.55,.0015)))
Z.selubung_kaki('lilit','wol_lilitan',-1.180,gel=.062)
Z.sepatu('sepatu','kulit_sepatu',tinggi=.040,tepi='tepi_sepatu')
Z.baju('tunik','wol_tunik',hem=-1.05,lengan=ALL-.015,longgar=.003,lengan_prof=[(0,.004),(.25,.006),(.42,.003),(ALL,.0015)],kibar=.036,lipat=.022,tepi='pita_tenun',tepi_w=.014,tepi_di=('hem','lengan'),ikat=-.590)
Z.baju('rantai','rantai_gelap',hem=-.90,lengan=.175,tebal=.0050,longgar=.005,kibar=.030,lipat=.012,ikat=-.590,belah=[('depan',-.80),('belakang',-.80)],leher=-.088,n=26000)
Z.sabuk('sabuk','kulit_sabuk',y=-.590,w=.0165,logam='emas_sepuh',keping=5,ujung=.15); p=Z.Sb(.045,0,.0075); [paku(K,'sabuk__garnet',Z.Sb(x,v,.0125),[[0,0,1.]],.0034,.0016) for x,v in((-.045,0),(.10,.0))]
Z.rambut(janggut=True)
H=Helm(Z,AX=.0985,AF=.1180,AB=.1200,Yb=.020,Yt=.176,profil=[(0,1),(.15,.975),(.35,.88),(.55,.72),(.75,.49),(.90,.26),(1,.085)])
H.kubah('perak_lembar'); H.pita_tegak('emas_sepuh',6,.0300,.0070,.09,.985,teb=.0012,fase=0,paku_='emas',jarak=.030,bentuk=lambda v:.26+.74*np.clip(1-v/.20,0,1)**1.3+.30*np.clip((v-.8)/.2,0,1),tepi='emas')
H.pita_datar('emas_sepuh',0,.135,paku_='emas',jarak=.0165,baris=2); H.puncak('emas_sepuh',((0,.024),(.003,.023),(.005,.010),(.016,.0085),(.020,.0095),(.022,.0005)))
H.pipi('emas_sepuh',panjang=.125,engsel='kulit_muda',paku_='emas',mutiara='emas'); H.tirai('rantai_gelap',rb=.140,mk=.05,buka=98,cincin=None)
LB=.76; lb=[(0,.0270),(.5,.0262),(.88,.0240),(.96,.0150),(1,.0008)]
KP=Kaku(); g=sarung_pedang(KP,LB,lb,logam='emas_sepuh',gelang=(.085,),nm='pedang',ujung=.045,gelang_h=.014); palang_pedang(KP,'pedang__emas_sepuh',.012,L=.040,h=.0080,t=.0130); gagang_pedang(KP,'pedang__gagang'); palang_pedang(KP,'pedang__emas_sepuh',-.053,L=.033,h=.0062,t=.0110); bonggol(KP,'pedang__emas_sepuh',-.057,'segitiga',r=.016,t=.010)
Z.gantung(KP,g,sisi=1,logam='emas_sepuh')
T=Kaku(); tombak_lengkap(T,-1.10,.95,.30,.0125,'tombak',bentuk=((0,.14,.24,.42,.82,1),(.0080,.0088,.0130,.0195,.0120,.0006)),besi='baja')
S=Kaku(); dl,bl=perisai_lingkar(S,.425,.030,TK=.009,umbo='besi',umbo_h=.095,umbo_r=.078,paku_='besi')
Z.ikut=dict(janggut='rantai')
Z.selesai(['celana','lilit','sepatu','tunik','rantai','sabuk','helm','pedang','tombak','perisai'],'helm',kanan=dict(K=T,grup='tombak',nama='tombak',r=.0125,titik=(-.40,-.52,.215),lantai=-1.112),perisai=dict(K=S,dalam=dl,belakang=bl,HZ=[0,0,-.046],r=.0098))
