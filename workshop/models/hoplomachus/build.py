# Hoplomachus sekitar tahun 70: tombak, belati, dan perisai perunggu bundar berhias perak dari barak Pompeii (MANN 5669, 5638)
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/roman/kit.py').read(),'roman/kit.py','exec'))
Z=Zirah('hoplomachus'); K=Z.K
Z.bahan('besi','besi_tempa','besi_gelap','besi_terang','perunggu','perunggu_terang','linen','linen_cawat','kulit_sabuk','tali_kulit','kulit_sarung','sol','kayu_tombak','kayu_gagang','kayu','kayu_perisai','tali_pegangan','tepi_perisai','kulit','tepi_sepatu','kuningan','tulang_gagang','gelap','perak',kain_bantal='linen #c6bda8',tali_gelap='kulit #4a3324',perunggu_gelap='perunggu #6b4c2a',bulu_bata='polos #9c4630')
Z.cawat('cawat','linen_cawat',sabuk='kulit_sabuk',logam='perunggu',y=-.590,turun=-.955,w=.045,sisi=.19)
Z.bantalan_kaki('bantalan','kain_bantal',y0=-.915,y1=-1.505,tebal=.015,gel=.050,tali='tali_gelap',sisi=0,nt=12)
W1,W2,W3=wajah_bulat(0,-.055,.030,.010),wajah_bulat(0,.060,.026,.009),wajah_bulat(0,.170,.022,.008)
ocrea_tinggi(Z,'betis','perunggu_terang',gambar=lambda a_,x:W1(a_,-x-.110)+W2(a_,-x+.120)+W3(a_,-x+.340))
Z.manica_kain('lengan','kain_bantal',n=9,tebal=.0080,sisi=-1,tali='tali_gelap',tangan=False)
H=helm_pinggiran(Z,'perunggu_terang',Yt=.180,depan=.066,samping=.068,belakang=.078,lengkung=.08,turun_b=.25); volut_dahi(H,'perunggu_terang',f=.12,naik=.20,t=72)
H.jambul_pelat('perunggu_terang',[(.088,.140),(.100,.180),(.112,.235),(.124,.300),(.128,.326),(.128,.326),(.108,.316),(.060,.290),(.0,.262),(-.060,.222),(-.110,.160),(-.138,.095),(-.142,.066)],isi=.016,rusuk=(.007,),titik=None)
H.bulu_samping('bulu_bata',tinggi=.24,t=88,f=.42,logam='perunggu_terang',nm='hias',lb=.020)
T=Kaku(); b=hasta(T,L=2.20,mata=.20)
S=Kaku(); SP=bundar_(.175,.018); qp=perisai_siap(S,SP,muka='perunggu_gelap',dalam='perunggu',tepi='perunggu',datar=False,TK=.0035,rt=.0030,genggam=.040,lebar_g=.11,tali='tali_kulit'); F=titik_muka(SP); a=np.linspace(0,2*np.pi,121)[:-1]; Pq=lambda r,t,o=.0006:F(np.asarray(r)*np.sin(t),np.asarray(r)*np.cos(t),o)
S.pipa('perisai__perunggu',Pq(.150,a),.0022,True,ns=6); [S.pipa('perisai__perunggu',Pq(.1605+sg*.0045*np.sin(a*24),a,.0010),.0017,True,ns=5) for sg in(1,-1)]
for i in range(16): S.bola('perisai__perunggu_terang',Pq(.1605,i*np.pi/8+.1,.002),.0044,(1,1,1),1)
for R_,n,l in((.1180,30,.0150),(.0500,14,.0120)):
    for i in range(n):
        t=2*np.pi*i/n; S.pipa('perisai__perak',Pq(R_,np.linspace(t,t+2*np.pi/n,5),.0006),.0010,ns=4)
        for k in(-1,0,1): e=np.linspace(0,1,6); S.pipa('perisai__perak',Pq(R_+k*l*.62*e**.8,t+l*e*(1 if k else 1.25)/R_,.0006+.0004*np.sin(np.pi*e)),l*.19*np.sin(np.pi*np.clip(e*.9+.06,0,1)),ns=5)
cz=F(0.,0.,0.); w_=wajah_bulat(0,0,.0215,.008); timbul(S,'perisai__perak',lambda x,y,o=0.:F(x,y,o),w_,1.,(-.025,.025),(-.025,.025),51,51,.0006,topeng_=lambda x,y:np.hypot(x,y)>.0248); [S.pipa('perisai__perak',np.array([F(.020*np.sin(t),.020*np.cos(t),.002),F(.027*np.sin(t+.15),.027*np.cos(t+.15),.003),F(.031*np.sin(t-.1),.031*np.cos(t-.1),.0015)]),np.array([.0022,.0018,.0006]),ns=5) for t in np.arange(14)*2*np.pi/14]
D=Kaku(); balok(D,'belati__besi',np.array([.045,.06,.20,.255,.295]),np.array([.014,.0145,.0125,.0080,.0006]),np.array([.0030,.0030,.0028,.0022,.0006]),1.2,nn=12); balok(D,'belati__tulang_gagang',np.array([.030,.032,.043,.046]),np.array([.020,.028,.028,.020]),np.array([.008,.011,.011,.008]),3.,nn=16); D.pipa('belati__tulang_gagang',np.array([[0,y,0] for y in np.linspace(-.060,.034,12)]),.0095+.0016*np.cos(np.linspace(0,6*np.pi,12)),ns=12); D.bola('belati__tulang_gagang',[0,-.070,0],.0165,(1,.9,1),2)
zg=float(F(0.,0.,0.)[2])-.040; [S.tambah(n_,(np.asarray(m[0])@sumbu([0,0,1.],-9.).T+[.020,.055,zg-.018],np.asarray(m[1])@sumbu([0,0,1.],-9.).T)+tuple(m[2:])) for n_,m in D.hasil().items()]
Z.selesai(['cawat','bantalan','betis','lengan','helm','belati','tombak','perisai'],'helm',kanan=dict(K=T,grup='tombak',nama='tombak',r=.0125,titik=(-.40,-.52,.215),lantai=b),perisai=qp)
