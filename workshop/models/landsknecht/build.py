# Landsknecht sekitar 1525: cetakan kayu Niklas Stor dan Daniel Hopfer. Baju dan celana bercelah dengan puff, topi lebar berbulu unta, zirah setengah badan, pedang dua tangan, Katzbalger.
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/greek/kit.py').read(),'greek/kit.py','exec'))
exec(compile(open('/home/claude/zirah/bengkel/europe/infantry.py').read(),'europe/infantry.py','exec'))
Z=Zirah('landsknecht'); K=Z.K
Z.bahan('rantai','baja','besi','besi_tempa','besi_gelap','kuningan','linen_putih','kulit_sabuk','tali_kulit','kulit_sarung','sol','gagang','tepi_sepatu','kulit_hitam',merah='wol_halus #9a2f24',oker='wol_halus #d9a441',puff='linen #efe3c4',puff_oker='linen #e2b457',kaus='wol_halus #d8c9a2',kaus_kaki='wol_halus #d8c9a2',garter='pita #2f5148',bulu_putih='linen #f1ebdd',bulu_merah='linen #b23a2c',batang_bulu='polos #cfc2a0',topi='wol_halus #26231f',haube='linen #c9b584')
for b in('bulu_putih','bulu_merah'): Z.BH[b]['dua']=True
# celana: kaus ketat di bawah, celana atas longgar sampai bawah lutut
kk=telapak(Z,'kaus','kaus_kaki')
Z.celana('kaus','kaus',bawah=-1.560,prof=((-.72,.002),(-.95,.002),(-1.10,.002),(-1.20,.0015),(-1.56,.0010)),tebal=.0050,lipat=.0008,n=8500)
Z.sepatu('sepatu','kulit_hitam',tinggi=-.010,lancip=.0,tepi='tepi_sepatu',tepi_w=.004); Z.W['_kaki']=kk; rapatkan_telapak(Z,'kaus','kaus_kaki',-.010)
Z.celana('celana','merah',bawah=-1.185,prof=((-.72,.006),(-.86,.018),(-.98,.022),(-1.06,.022),(-1.11,.014),(-1.150,.004),(-1.185,.006)),tebal=.0060,lipat=.0020,n=10000)
T,L=Z.tungkai(-.800,-1.185,.0026); Kk,Kn=Kaku(),Kaku(); t_=lambda d:W(d)
D=[(t_(a),.5*(x0+.292),.292-x0,.0125,.0125,0.) for a,x0 in((0,.055),(33,.085),(165,.055),(198,.03),(231,.015),(264,.0),(297,.0),(330,.02))]; celah_banyak(Z,'celana','puff','merah',T,D,sisi='kanan',K=Kk,nu=23,nv=6,kerut=7.,bentuk=.50)      # tungkai kanan: celah tegak panjang
D=[(t_(a+(14 if j%2 else 0)),x,.088,.0105,.0130,38.) for j,x in enumerate(np.arange(.035,.300,.048)) for a in np.arange(0,360,40) if not(50<(a+14*(j%2))%360<140 and x<.17)]; celah_banyak(Z,'celana','puff_oker','merah',T,D,sisi='kiri',K=Kn,nu=9,nv=5,kerut=4.)      # tungkai kiri: celah miring pendek berjajar
for q in(Kk,Kn): [K.tambah(n,m) for n,m in q.hasil().items()]
T2,L2=Z.tungkai(-1.130,-1.215,.0); tt=np.linspace(0,2*np.pi,73)      # ikat lutut: pita dan gumpalan kain
for sg in(1,-1):
    q=Kaku(); q.lembar('celana__garter',lambda a,v:T2(a,.036+.011*np.asarray(v),.0016),tt,np.linspace(-1,1,5),0.,.0022,T2.luar); p=T2(np.array([W(262)]),np.array([.036]),.007)[0]; n_=u_(T2.luar(p[None]))[0]; tg=np.cross(n_,T2.d)
    for s_ in(1,-1): e=np.linspace(0,2*np.pi,17)[:-1]; q.isi('celana__garter',[Sj.pita(np.array([p,p+s_*tg*.014-T2.d*.010+n_*.004,p+s_*tg*.032-T2.d*.006+n_*.005,p+s_*tg*.034+T2.d*.008+n_*.004,p+s_*tg*.014+T2.d*.006+n_*.005,p]),np.repeat([T2.d],6,0),.0016,.0075)]); q.isi('celana__garter',[Sj.pita(np.array([p+n_*.002+s_*tg*(.004+.016*e_)+T2.d*.075*e_ for e_ in np.linspace(0,1,7)]),np.repeat([tg],7,0),.0016,.0070)])
    q.bola('celana__garter',p+n_*.003,.0065,(1,1,1),1); [K.tambah(n,m if sg>0 else cermin([m])[0]) for n,m in q.hasil().items()]
Z.tambah_medan(('celana__puff','celana__puff_oker'))
# kemeja, lalu baju dengan lengan menggembung dua tingkat
Z.baju('kemeja','linen_putih',hem=-.750,lengan=ALL+.003,tebal=.0040,longgar=.0008,lengan_prof=[(0,.002),(ALL-.05,.001),(ALL,-.0006)],kibar=.0,lipat=.0,leher=-.108,kerah=.022,kerut=.0008,n=13000)
Z.baju('wams','merah',hem=-.766,lengan=ALL-.022,tebal=.0062,longgar=.004,lengan_prof=[(0,.006),(.07,.020),(.17,.034),(.245,.028),(.290,.008),(.330,.018),(.40,.030),(.455,.022),(ALL-.055,.003),(ALL,.001)],kibar=.006,lipat=.002,leher=-.150,leher_lebar=.03,ikat=-.600,cekik=.003,kerut=.0004,n=17000)
TL=tabung_penuh(Z,.02,ALL-.012)
D=[(W(a),.162,.215 if 60<a<300 else .235,.0135,.0135,0.) for a in np.arange(0,360,30) if not 150<a<215]+[(W(a),.195,.15,.0110,.0085,0.) for a in(165,195)]+[(W(a),.392,.160,.0120,.0125,0.) for a in np.arange(15,360,36)]; celah_banyak(Z,'wams','puff','merah',TL,D,lengan=TL,nu=17,nv=6,kerut=5.,bentuk=.50)
t=np.linspace(0,2*np.pi,61); KT_=Kaku(); KT_.lembar('x',lambda a,v:TL(a,.290+.0085*np.asarray(v),.0012),t,np.linspace(-1,1,5),0.,.0022,lambda Q:Q-TL.pusat(np.zeros(1)+0.,np.array([.29]))[0]); m=KT_.hasil()['x']; pasang_lengan(Z,'wams__garter',(m[0],m[1],m[2],np.asarray(m[3]) if len(m)>3 and m[3] is not None else np.zeros((len(m[0]),2))),TL.pusat(np.zeros(1),np.array([.29]))[0]+.45*(np.asarray(m[0])-TL.pusat(np.zeros(1),np.array([.29]))[0]))
# mantel rantai pendek (Bischofsmantel), lalu zirah setengah badan
Z.zirah_dada('zirah','baja',y0=-.580,y_leher=-.200,y_ketiak=-.400,ruang=.006,teb=.0018,relief=lambda t,y:.020*np.clip(np.cos(t),0,1)**1.2*np.exp(-((y+.400)/.110)**2),kembang=.008,tepi=.0046,nu=39,nv=27)
Z.rok_bilah('zirah','baja',-.575,2,h=.034,kembang=.0080,paku_='besi_tempa'); Z.tambah_medan(('zirah__baja',))
for sg in(1,-1):
    for i in range(4): Z.lempeng_badan('zirah','baja',lambda v,i=i:(.084-.004*i)*np.ones_like(np.asarray(v,float)),-.655-.046*i,-.712-.046*i,t0=sg*40,ruang=.0050-.0011*i+.0030,teb=.0015,tepi=.0019,nu=15,nv=6)
Z.tambah_medan(('zirah__baja',))
Z.tudung('kerah','rantai',rb=.205,atas=-.120,miring=.10,muka=((0,.3),(.01,.01)),tebal=.0054,jarak=.0030,n=13000)
Z.rambut(janggut=True,n=2200)
# Katzbalger melintang rendah di perut, seperti di cetakan kayu
Z.sabuk('sabuk','kulit_sabuk',y=-.606,w=.0120,logam='kuningan',ujung=.10)
LB=.68; lb=[(0,.0225),(.5,.0215),(.86,.0205),(.96,.0150),(1,.0060)]; KP=Kaku(); g=sarung_pedang(KP,LB,lb,logam='besi_tempa',gelang=(.05,.17),nm='katzbalger'); gagang_katzbalger(KP,'katzbalger'); Z.gantung(KP,g,sisi=1,pit=(24,32,40),yaw=(-60,-45,-30),zz=(.05,.08,.11),x0=.02,lengan_=False,tali_w=.0080)
H=Helm(Z,AX=.0990,AF=.1180,AB=.1230,Yb=.040,Yt=.140,profil=[(0,1),(.3,.96),(.6,.80),(.85,.50),(1,.03)]); H.dinding_garis('haube',[(180,.060),(150,.060),(120,.058),(104,.050),(92,.030),(80,.010),(66,.003),(40,.001),(0,.001)],rr=.0022); topi_landsknecht(H,'topi','merah','oker','bulu_putih','bulu_merah','batang_bulu',haube='haube')
T=Kaku(); pedang_dua_tangan(T,'pedang')
pr=u_(np.array([-.30,1.,.16])); gk=np.array([-.17,-.415,.300]); mt=np.array([1.,.3,.35]); mt=u_(mt-pr*(pr@mt))
Z.ikut=dict(janggut='kemeja')
Z.selesai(['kaus','sepatu','celana','kemeja','wams','zirah','kerah','sabuk','helm','katzbalger','pedang'],'katzbalger',kanan=dict(K=T,grup='pedang',nama='pedang',r=.0158,titik=gk.tolist(),poros=pr.tolist(),mata=mt.tolist(),dua_tangan=dict(r=.0150,nama='pedang_kiri',titik=(gk-pr*.235).tolist(),poros=pr.tolist())))
