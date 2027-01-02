# Triarius Republik menurut Polybios dan relief Ahenobarbus: baju rantai berpelapis bahu, sepasang pelindung kaki, hasta
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/roman/kit.py').read(),'roman/kit.py','exec'))
Z=Zirah('triarius'); K=Z.K
Z.bahan('besi','besi_tempa','besi_gelap','besi_terang','perunggu','perunggu_terang','linen','linen_cawat','kulit_sabuk','tali_kulit','kulit_sarung','sol','kayu_tombak','kayu_gagang','kayu','kayu_perisai','tali_pegangan','tepi_perisai','kulit','tepi_sepatu','rantai','tulang_gagang',wol_tunik='wol_halus #9a4a34',bulu_hitam='polos #262226',muka='kulit #d3c49f',rusuk_hitam='polos #33302d',tepi_rantai='kulit #6a4630')
Z.cawat('cawat','linen_cawat',sabuk=None,turun=-.80)
Z.sandal(naik=.040,silang=3)
Z.tunika(hem=-1.02,lengan=.18)
Z.pelindung_kaki('betis','perunggu_terang',y0=-1.050,y1=-1.475,sudut=112,lebih=.0055,relief=lambda a,x:.0035*np.exp(-((a*.06)/.006)**2)*ss((x-.07)/.03)+.006*np.exp(-(((x-.045)/.040)**2+((a*.06)/.045)**2)),tali='tali_kulit',n_tali=2)
Z.hamata('rantai',hem=-.905,lengan=.018); Z.bahu_ganda('rantai',bentuk='lidah',tepi='tepi_rantai',y0=-.335,x0=.030,x1=.128)
F=Z.muka_badan(1); x=np.linspace(-.062,.062,13); p=F(x,0*x-.312,.0030); p[:,2]=np.maximum(p[:,2],N.gaussian_filter1d(p[:,2],3,mode='nearest')); K.pipa('rantai2__perunggu_terang',p,.0042,ns=9); paku(K,'rantai2__perunggu_terang',p[[1,6,11]]+[0,0,.002],[[0,0,1.]],.0078,.0050)
Z.sabuk('sabuk','kulit_sabuk',y=-.600,w=.0200,logam='besi_tempa',ujung=.12)
H=helm_montefortino(Z,'perunggu',Yt=.216,leher=.040); H.bulu_tegak('bulu_hitam',3,tinggi=.44)
c=H.pusat(); [K.pipa('kabuto_puncak__perunggu_terang',c+np.stack([.0112*np.sin(W(i*45)+e*.34),.0185+.0045*np.cos(e*2.2),.0112*np.cos(W(i*45)+e*.34)],1),.0009,ns=4) for i in range(8) for e in[np.linspace(-1,1,9)]]
KP=Kaku(); g=pendek_sarung(KP); Z.gantung(KP,g,sisi=-1,pit=(72,80),yaw=(-8,0),zz=(-.01,.03,.06))
T=Kaku(); b=hasta(T,L=2.20,mata=.25,r=.0130)
S=Kaku(); SP=scutum(.65,1.20,.12,'lonjong',p=2.9); qp=perisai_siap(S,SP,muka='muka',dalam='kayu_perisai',tepi='rusuk_hitam',genggam=.040); tepi_logam(S,SP,'besi_tempa',rv=.62); spina(S,SP,'rusuk_hitam',pelat='besi_tempa',pw=.060,ph=.045,w0=.009,w1=.046,L1=.15,h1=.046)
Z.selesai(['cawat','sepatu','tunik','betis','rantai','sabuk','helm','pedang','tombak','perisai'],'pedang',kanan=dict(K=T,grup='tombak',nama='tombak',r=.0130,titik=(-.40,-.52,.215),lantai=b),perisai=qp)
