# Prajurit berkuda Piast sekitar 1015: helm berlapis emas dari Giecz, baju rantai Lednica, tombak, pedang, perisai bundar
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/eastern/kit.py').read(),'eastern/kit.py','exec'))
Z=Zirah('piast'); K=Z.K
Z.bahan('rantai','baja','besi','besi_gelap','perak','kulit_sabuk','tali_kulit','kulit_sarung','kulit_sepatu','tepi_sepatu','sol','papan','tepi_perisai','tali_pegangan','gagang','tanduk','linen','rambut_kepala',emas_sepuh='perunggu #d2a648',tembaga_pita='perunggu #b9793f',bulu_kuda='rambut #7c1f1a',kayu_tombak='kayu #a58357',wol_tunik='wol #74262a',pita_tenun='pita #c6a04e',wol_celana='wol #474436',wol_lilitan='wol #8d7c5d',muka='wol #b8a273')
Z.celana('celana','wol_celana',bawah=-1.48,prof=((-.72,.010),(-.95,.016),(-1.10,.013),(-1.19,.004),(-1.55,.0015)))
Z.selubung_kaki('lilit','wol_lilitan',-1.185,gel=.050)
Z.sepatu('sepatu','kulit_sepatu',tinggi=.050,tepi='tepi_sepatu')
Z.baju('tunik','wol_tunik',hem=-1.10,lengan=ALL-.012,longgar=.003,lengan_prof=[(0,.004),(.25,.005),(.42,.003),(ALL,.0015)],kibar=.036,lipat=.023,tepi='pita_tenun',tepi_w=.013,tepi_di=('hem','lengan'),ikat=-.590)
Z.baju('rantai','rantai',hem=-.99,lengan=.275,tebal=.0050,longgar=.005,lengan_prof=[(0,.006),(.22,.008),(.28,.012)],kibar=.030,lipat=.013,ikat=-.590,belah=[('depan',-.78),('belakang',-.78)],n=27000)
Z.sabuk('sabuk','kulit_sabuk',y=-.590,w=.0140,logam='besi',ujung=.16)
Z.rambut(janggut=True)
H=Helm(Z,AX=.0985,AF=.1180,AB=.1200,Yb=.020,Yt=.210,profil=[(0,1),(.13,.975),(.30,.875),(.48,.69),(.66,.45),(.82,.25),(.94,.14),(1,.100)])
H.kubah('emas_sepuh'); H.pita_tegak('tembaga_pita',4,.0058,.0040,.03,.97,teb=.0010,fase=np.pi/4,paku_='emas_sepuh',jarak=.0135,nm='sambungan',tepi='emas_sepuh')
t0=np.linspace(W(50),W(310),70); gel=lambda a:.095+.014*np.abs(np.sin(a*9)); q=H.tahap('tepi',20,[0,.05,-.04]); K.lembar(f'{q}__perak',lambda a,b:H(a,gel(a)*np.asarray(b)),np.linspace(W(50),W(310),121),np.linspace(0,1,5),H.teb+.0002,.0012,H.luar)
st=lambda R,r,n=4:[(rr*np.sin(a),rr*np.cos(a)) for i in range(2*n) for a,rr in[(i*np.pi/n,R if i%2==0 else r)]]
H.tempel('perak',[(a,b) for a,b in st(.030,.0085)],np.pi/2,.38,nm='bintang',cermin_=True,tepi='besi_gelap'); q=H.tahap('bintang',17,[0,.02,.12]); [paku(K,f'{q}__perak',H(s_*np.pi/2,.38,H.teb+.0012),H.n(s_*np.pi/2,.38),.0052,.0050) for s_ in(1,-1)]
tr=[(-.058,.004),(.058,.004),(.058,.015),(.036,.018),(.0315,.034),(.0270,.060),(.0205,.080),(.0195,.058),(.0165,.034),(.0095,.022),(.0075,.050),(.0065,.085),(0,.117)]; H.tempel('perak',tr+[(-x,y) for x,y in tr[::-1][1:] if (x,y) not in((.058,.004),)][:-1],0.,0.,nm='trisula',urut=15,tepi='besi_gelap')
q=H.tahap('trisula',15,[0,.02,.12]); [paku(K,f'{q}__besi_gelap',H(x/H.Re(0.),y/H.LP,H.teb+.0009),H.n(0.,y/H.LP),.0026,.0006) for x,y in((0,.045),(0,.065),(0,.085),(.025,.052),(-.025,.052),(.025,.066),(-.025,.066),(-.040,.010),(-.020,.010),(0,.010),(.020,.010),(.040,.010))]
H.tempel('perak',st(.036,.014),0.,.99,nm='puncak',urut=10,geser=(0,.20,0),teb=.0010); H.puncak('perak',((0,.013),(.006,.011),(.020,.0090),(.024,.0125),(.030,.0125),(.034,.0085),(.060,.0075),(.064,.0100),(.070,.0100),(.072,.0060)))
H.rumbai('bulu_kuda',n=90,panjang=.17,r=.0014); H.tirai('rantai',rb=.146,mk=.05,buka=52,cincin='besi')
LB=.78; lb=[(0,.0255),(.3,.0245),(.7,.0210),(.90,.0155),(.97,.0080),(1,.0004)]
KP=Kaku(); g=sarung_pedang(KP,LB,lb,logam='besi',gelang=(.075,),nm='pedang'); palang_pedang(KP,'pedang__besi',.012,L=.075,h=.0052,t=.0075); gagang_pedang(KP,'pedang__gagang'); bonggol(KP,'pedang__besi',-.046,'kacang',r=.029,t=.0095)
Z.gantung(KP,g,sisi=1,logam='besi')
T=Kaku(); tombak_lengkap(T,-1.10,.93,.33,.0125,'tombak',bentuk=((0,.16,.28,.44,.82,1),(.0080,.0088,.0130,.0195,.0115,.0006)),besi='baja'); bubut(T,'tombak__tanduk',[.855,.857,.875,.877],[.0120,.0150,.0150,.0120],16)
S=Kaku(); dl,bl=perisai_lingkar(S,.40,.030,TK=.009,umbo='besi',umbo_r=.068)
Z.ikut=dict(janggut='rantai')
Z.selesai(['celana','lilit','sepatu','tunik','rantai','sabuk','helm','pedang','tombak','perisai'],'helm',kanan=dict(K=T,grup='tombak',nama='tombak',r=.0125,titik=(-.40,-.52,.215),lantai=-1.112),perisai=dict(K=S,dalam=dl,belakang=bl,HZ=[0,0,-.046],r=.0098))
