# Draconarius sekitar tahun 350: panji naga dari Niederbieber, helm berjambul besi Intercisa 4, baju rantai, kalung emas
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/roman/kit.py').read(),'roman/kit.py','exec'))
Z=Zirah('draconarius'); K=Z.K
Z.bahan('besi','besi_tempa','besi_gelap','besi_terang','perunggu','perunggu_terang','linen','linen_cawat','kulit_sabuk','tali_kulit','kulit_sarung','sol','kayu_tombak','kayu_gagang','kayu','kayu_perisai','tali_pegangan','tepi_perisai','kulit','tepi_sepatu','kuningan','tulang_gagang','gelap','perak','emas_sepuh','rantai','gading',wol_celana='wol #6b5440',wol_tunik='linen #e3dbc6',tenun='wol_halus #6e2f52',kulit_sepatu='kulit #5c3c26',perak_sepuh='perak #d8c48e',kain_merah='wol_halus #9c2f28',kain_kuning='wol_halus #d0a03c',tembaga_emas='emas_sepuh #c99a48')
Z.celana('celana','wol_celana',gombrong=.0)
Z.sepatu_tali('sepatu','kulit_sepatu',tinggi=.115)
Z.tunika(hem=-1.040,lengan=.50,lengan_prof=[(0,.006),(.20,.010),(.38,.007),(.50,.003)],tepi='tenun',tepi_w=.028,tepi_di=('lengan',))
Z.hamata('rantai',hem=-.900,lengan=.235)
Z.sabuk('sabuk','kulit_sabuk',y=-.600,w=.0250,logam='perunggu_terang',ujung=.14)
kalung_batang(Z,'kalung','emas_sepuh',y=-.158,r=.0048,condong=.034)
H=helm_bubungan(Z,'perak_sepuh',Yt=.168,pipi=PIPI_LEBAR,bubung=.002,pipi_p=.128,paku_='perak',w=.0060); Z.gabung_tahap(rusuk='kubah')
H.jambul_pelat('perak_sepuh',[(.108,.105),(.128,.150),(.142,.205),(.140,.248),(.120,.262),(.060,.262),(.0,.255),(-.060,.236),(-.105,.196),(-.128,.142),(-.130,.100)],isi=.004,rusuk=(.006,),titik=None); H.tahap('hias',17,(0,.02,.12)); a=np.linspace(0,2*np.pi,121)[:-1]; [H.garis_kubah('perak',a,0*a+f,.0012,tutup=True,nm='hias') for f in(.10,.135)]
for sg in(1,-1): a=np.linspace(0,2*np.pi,29)[:-1]; G=lambda x,y:H(sg*W(24)+np.asarray(x)/.11,.34+np.asarray(y)/H.LP,.0010); K.pipa('kabuto_hias__perak_sepuh',G(.019*np.cos(a),.0095*np.sin(a)),.0015,True,ns=6); K.bola('kabuto_hias__perak_sepuh',G(0.,0.),.0062,(1,1,.5),2); e=np.linspace(-1,1,13); K.pipa('kabuto_hias__perak_sepuh',G(.024*e,.019-.010*e**2),.0016,ns=6); K.pipa('kabuto_hias__perak_sepuh',H(sg*W(90)+.20*np.cos(e*np.pi/2),.03+.13*np.cos(e*np.pi/2)*0+.13*(1-e**2),.0010),.0014,ns=5)
KP=Kaku(); g=gladius(KP,'spatha_lebar',sarung='kulit_sarung',logam='perunggu',LB=.72,hias=False); Z.telamon(KP,g,w=.0130)
T=Kaku(); b=tiang(T,'panji',bawah=-1.10,atas=1.36,r=.0140); naga(T,'panji',y=1.30,logam='tembaga_emas',kain=('kain_merah','kain_kuning'),L=1.60,r=.072,gigi='perak')
Z.selesai(['celana','sepatu','tunik','rantai','sabuk','kalung','helm','pedang','panji'],'pedang',kanan=dict(K=T,grup='panji',nama='panji',r=.0140,titik=(-.40,-.50,.215),lantai=b))
