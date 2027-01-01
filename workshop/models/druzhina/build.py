# Druzhina Rus Kiev sekitar tahun 970: tunik, baju rantai, helm kerucut dengan pelindung hidung, pedang, tombak, dan perisai bundar.
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/eastern/kit.py').read(),'eastern/kit.py','exec'))
Z=Zirah('druzhina'); K=Z.K
Z.bahan('rantai','baja','besi','besi_gelap','besi_tempa','perunggu','perak','linen','kulit_sabuk','tali_kulit','kulit_sarung','kulit_sepatu','tepi_sepatu','sol','kayu_tombak','papan','tepi_perisai','tali_pegangan','gagang','rambut_kepala',wol_tunik='wol #2f4668',pita_tenun='pita #b08a4a',wol_celana='wol #4b4a3c',wol_lilitan='wol #8a7654',muka='wol #7d2c22')
Z.celana('celana','wol_celana',bawah=-1.48,prof=((-.72,.010),(-.95,.018),(-1.10,.014),(-1.19,.004),(-1.55,.0015)))
Z.selubung_kaki('lilit','wol_lilitan',-1.185,gel=.052)
Z.sepatu('sepatu','kulit_sepatu',tinggi=.045,tepi='tepi_sepatu')
Z.baju('tunik','wol_tunik',hem=-1.06,lengan=ALL-.015,longgar=.003,lengan_prof=[(0,.003),(.25,.004),(.42,.003),(ALL,.0015)],kibar=.050,lipat=.022,tepi='pita_tenun',tepi_di=('hem','lengan'),ikat=-.590)
Z.baju('rantai','rantai',hem=-.93,lengan=.29,tebal=.0050,longgar=.004,lengan_prof=[(0,.005),(.22,.007),(.30,.011)],kibar=.032,lipat=.012,ikat=-.590,belah=[('depan',-.80),('belakang',-.80)],n=26000)
Z.sabuk('sabuk','kulit_sabuk',y=-.590,w=.0105,logam='perak',keping=9,ujung=.17)
Z.rambut(janggut=True)
H=Helm(Z,AX=.1010,AF=.1190,AB=.1210,Yb=.020,Yt=.190,profil=[(0,1),(.14,.975),(.32,.88),(.52,.71),(.72,.46),(.90,.18),(1,.035)])      # keliling sekitar 71 cm
H.kubah('besi'); H.pita_tegak('besi',4,.0135,.0075,.05,.97,teb=.0010,fase=np.pi/4,paku_='besi_tempa',jarak=.016,nm='sambungan'); H.pita_datar('besi',0,.13,paku_='besi_tempa',jarak=.020)
H.puncak('besi',((0,.014),(.004,.011),(.012,.0060),(.026,.0042),(.036,.0006))); H.tirai('rantai',rb=.142,mk=.05,buka=52,cincin='besi_tempa')
LB=.78; lb=[(0,.0300),(.3,.0285),(.7,.0240),(.90,.0175),(.97,.0090),(1,.0004)]
KP=Kaku(); g=sarung_pedang(KP,LB,lb,logam='perunggu',gelang=(.075,),nm='pedang'); palang_pedang(KP,'pedang__perak',.012,L=.055,h=.0090,t=.0110); gagang_pedang(KP,'pedang__gagang'); palang_pedang(KP,'pedang__perak',-.054,L=.042,h=.0070,t=.0100); bonggol(KP,'pedang__perak',-.060,'cuping',r=.024,t=.010)
Z.gantung(KP,g,sisi=1,logam='perak')
T=Kaku(); tombak_lengkap(T,-1.10,1.00,.30,.0125,'tombak',bentuk=((0,.10,.18,.36,.80,1),(.0080,.0088,.0160,.0210,.0125,.0006)),besi='baja')
S=Kaku(); dl,bl=perisai_lingkar(S,.425,.0,TK=.009,umbo='besi',dalam='papan')
Z.ikut=dict(janggut='rantai')
Z.selesai(['celana','lilit','sepatu','tunik','rantai','sabuk','helm','pedang','tombak','perisai'],'helm',kanan=dict(K=T,grup='tombak',nama='tombak',r=.0125,titik=(-.40,-.52,.215),lantai=-1.112),perisai=dict(K=S,dalam=dl,belakang=bl,HZ=[0,0,-.046],r=.0098))
