# Zirah yang dikaitkan dengan Santo Wenceslaus sekitar 980: helm kerucut berhidung salib, baju rantai selutut, tirai rantai bertepi emas
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/eastern/kit.py').read(),'eastern/kit.py','exec'))
Z=Zirah('wenceslaus'); K=Z.K
Z.bahan('baja','besi','besi_gelap','perak','perunggu','kulit_sabuk','tali_kulit','kulit_sarung','kulit_sepatu','tepi_sepatu','sol','kayu_tombak','papan','tepi_perisai','tali_pegangan','gagang','linen','rambut_kepala',rantai='rantai #999ca2',rantai_emas='rantai #d8a93f',wol_tunik='wol #26405f',pita_tenun='pita #a3432f',wol_celana='wol #5b4a36',wol_lilitan='wol #8b7a58',muka='wol #8a7448'); Z.BH['rantai']['ubin']=.024; Z.BH['rantai_emas']['ubin']=.024
Z.celana('celana','wol_celana',bawah=-1.48,prof=((-.72,.008),(-.95,.012),(-1.10,.010),(-1.19,.004),(-1.55,.0015)))
Z.selubung_kaki('lilit','wol_lilitan',-1.180,gel=.055)
Z.sepatu('sepatu','kulit_sepatu',tinggi=.042,tepi='tepi_sepatu')
Z.baju('tunik','wol_tunik',hem=-1.13,lengan=ALL-.008,longgar=.003,lengan_prof=[(0,.003),(ALL,.0012)],kibar=.036,lipat=.022,tepi='pita_tenun',tepi_w=.014,tepi_di=('hem',),ikat=-.590)
Z.baju('rantai','rantai',hem=-1.07,lengan=ALL-.040,tebal=.0050,longgar=.004,lengan_prof=[(0,.006),(.25,.008),(ALL,.007)],kibar=.034,lipat=.014,ikat=-.590,belah=[('depan',-.78),('belakang',-.78)],leher=-.100,n=30000)
Z.sabuk('sabuk','kulit_sabuk',y=-.590,w=.0140,logam='perunggu',ujung=.16)
Z.rambut(janggut=True)
H=Helm(Z,AX=.1045,AF=.1220,AB=.1235,Yb=.022,Yt=.190,profil=[(0,1),(.15,.965),(.35,.845),(.55,.65),(.75,.41),(.90,.19),(1,.030)])
H.kubah('besi'); H.pita_datar('besi_gelap',0,.105,paku_='perak',jarak=.021,baris=2,tepi='perak')
t=np.linspace(-np.pi,np.pi,241); [K.pipa(H.tahap('dahi',20,[0,.05,.03])+'__perak',H(t,.052+.022*np.sin(t*19+f),H.teb+.0024)[:-1],.0011,True,ns=4) for f in(0,np.pi)]      # jalinan pita dahi
H.puncak('besi',((0,.0045),(.004,.0025),(.008,.0004)))
# pelindung hidung berbentuk salib: palang alis bergerigi, batang tegak berujung bulat, hidung turun
H.hidung('besi_gelap',w=.0125,panjang=.058,teb=.0030,f0=.10,ujung=1.32,tepi='perak')
al=[(x,.019+.0042*abs(np.sin(x*150))+.006*(1-abs(x)/.09)) for x in np.linspace(.090,.013,15)]; br=[(.0036,.030),(.0030,.072),(.0058,.078),(.0062,.084),(0,.0905)]
kanan_=al+br; poly=kanan_+[(-x,y) for x,y in kanan_[::-1][1:]]; bawah=[(-.090,.011),(-.060,.0075),(-.030,-.001),(-.012,-.004),(.012,-.004),(.030,-.001),(.060,.0075),(.090,.011)]
H.tempel('besi_gelap',poly+bawah,0.,0.,teb=.0026,nm='hidung',urut=15,tepi='perak'); q=H.tahap('hidung',15,[0,-.02,.12]); R=H.Re(0.)
for x,y,r in((.086,.016,.0068),(-.086,.016,.0068),(0,.083,.0072)): p=H(x/R,y/H.LP,H.teb+.0026); paku(K,f'{q}__perak',p,H.n(x/R,y/H.LP),r,.0045)
# sosok berlengan terentang dari perak pada salib
S_=lambda L,r=.0013:K.pipa(f'{q}__perak',np.array([H(x/R,y/H.LP,H.teb+.0036) for x,y in L]),r,ns=5)
S_([(-.060,.013),(-.040,.013),(-.018,.012),(0,.016),(.018,.012),(.040,.013),(.060,.013)],.0018); S_([(-.006,.020),(-.007,.027),(0,.031),(.007,.027),(.006,.020),(0,.017),(-.006,.020)]); S_([(0,.034),(.002,.045),(-.002,.056),(0,.070)],.0011)
Kh=H.Fh; e=np.linspace(.35,-.90,22); [K.pipa(f'{q}__perak',Kh(.55*np.sin(e*9+f),e)+[0,0,.0034],.0010,ns=4) for f in(0,np.pi)]; balok(K,f'{q}__besi_gelap',np.array([0,.004,.009]),np.array([.0035,.0022,.0004]),np.array([.0016,.0014,.0004]),2.,nn=8,ke=lambda Q:Kh(0.,-1.)+np.stack([Q[...,0],-Q[...,1],Q[...,2]+.0014],-1))
H.tirai('rantai',rb=.140,mk=.05,buka=58,cincin='perak',tepi='rantai_emas')
LB=.76; lb=[(0,.0240),(.3,.0230),(.7,.0200),(.90,.0150),(.97,.0080),(1,.0004)]
KP=Kaku(); g=sarung_pedang(KP,LB,lb,logam='perunggu',gelang=(.075,),nm='pedang'); palang_pedang(KP,'pedang__besi',.012,L=.060,h=.0065,t=.0090); gagang_pedang(KP,'pedang__gagang'); palang_pedang(KP,'pedang__besi',-.052,L=.036,h=.0058,t=.0090); bonggol(KP,'pedang__besi',-.057,'cuping',r=.021,t=.010)
Z.gantung(KP,g,sisi=1,logam='perunggu')
T=Kaku(); tombak_lengkap(T,-1.10,.95,.32,.0125,'tombak',bentuk=((0,.22,.34,.50,.84,1),(.0080,.0088,.0130,.0200,.0120,.0006)),besi='baja'); [keping(T,'tombak__baja',np.array([(0,0),(.034,.006),(.036,.014),(0,.018)])*[s_,1],-.0016,.0016,lambda Q,s_=s_:np.stack([Q[:,0]+s_*.007,Q[:,1]+.975,Q[:,2]],1)) for s_ in(1,-1)]
S=Kaku(); dl,bl=perisai_lingkar(S,.40,.035,TK=.009,paku_='besi')
Z.ikut=dict(janggut='rantai')
Z.selesai(['celana','lilit','sepatu','tunik','rantai','sabuk','helm','pedang','tombak','perisai'],'helm',kanan=dict(K=T,grup='tombak',nama='tombak',r=.0125,titik=(-.40,-.52,.215),lantai=-1.112),perisai=dict(K=S,dalam=dl,belakang=bl,HZ=[0,0,-.046],r=.0098))
