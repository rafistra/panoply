# Veles Republik menurut Polybios VI.22: helm polos berkulit serigala, parma bundar, lembing ringan, tanpa zirah
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/roman/kit.py').read(),'roman/kit.py','exec'))
Z=Zirah('veles'); K=Z.K
Z.bahan('besi','besi_tempa','besi_gelap','besi_terang','perunggu','perunggu_terang','linen','linen_cawat','kulit_sabuk','tali_kulit','kulit_sarung','sol','kayu_tombak','kayu_gagang','kayu','kayu_perisai','tali_pegangan','tepi_perisai','kulit','tepi_sepatu','bulu_serigala','gading','gelap',wol_tunik='wol_halus #ddd2b8',muka=dict(jenis='ubin',peta='shield.jpg',kasar=.7))
Z.cawat('cawat','linen_cawat',sabuk=None,turun=-.80)
Z.sandal(naik=.036,silang=3)
Z.tunika(hem=-1.015,lengan=.19)
Z.sabuk('sabuk','kulit_sabuk',y=-.600,w=.0175,logam='besi_tempa',ujung=.12)
H=Helm(Z,AX=.1010,AF=.1200,AB=.1230,Yb=.038,Yt=.196,pang=2.1,profil=[(0,1),(.16,.975),(.36,.885),(.56,.735),(.74,.535),(.88,.325),(.96,.17),(1,.05)]); H.kubah('perunggu',gulung=.0020); H.tengkuk_pelat('perunggu',lebar=.030,w=56,miring=.5,rusuk=0); H.tali_dagu('tali_kulit',nm='tengkuk'); H.dudukan_jambul('perunggu','kenop')
kulit_hewan(Z,H,'serigala',nm='kulit',lepas=True,panjang=-.400,bahu=.150)
KP=Kaku(); g=pendek_sarung(KP,LB=.50); Z.gantung(KP,g,sisi=-1,pit=(70,78),yaw=(-8,0),zz=(-.01,.03,.06))
def lembing_veles(T,x=0.,z=0.,y0=-.50,L=1.10,mata=.23,nm='tombak'): q=Kaku(); bubut(q,f'{nm}__kayu_tombak',np.linspace(y0,y0+L-mata+.03,16),np.interp(np.linspace(0,1,16),[0,.5,1],[.0080,.0092,.0085]),12); bubut(q,f'{nm}__besi_tempa',y0+L-mata+np.array([-.045,-.043,.0,.035]),[.0088,.0104,.0092,.0050],12); balok(q,f'{nm}__besi_tempa',y0+L-mata+np.linspace(.03,mata,8),np.linspace(.0048,.0005,8),np.linspace(.0048,.0005,8),2.,nn=4); [T.tambah(n_,(np.asarray(m[0])+[x,0,z],)+tuple(m[1:])) for n_,m in q.hasil().items()]
T=Kaku(); lembing_veles(T,y0=-.52)
c=Cat(.90,.90,'#dccda8'); a=np.linspace(0,2*np.pi,121); c.garis([(.385*np.cos(x),.385*np.sin(x)) for x in a],'#7e2c24',.030); c.simpan(AS(Z)+'shield.jpg')
S=Kaku(); SP=bundar_(.45,.050); qp=perisai_siap(S,SP,muka='muka',dalam='kayu_perisai'); umbo(S,SP,'besi_tempa',r=.062,h=.050,flens=.018); z=zmuka(SP)
for i in range(6): lembing_veles(S,x=-.045+.018*i,z=float(z(.0,0.))-.052-.012*(i%2),y0=-.52-.03*(i%3),nm='lembing')
Z.selesai(['cawat','sepatu','tunik','sabuk','helm','kulit','pedang','tombak','lembing','perisai'],'pedang',kanan=dict(K=T,grup='tombak',nama='lembing',r=.0092,titik=(-.36,-.60,.22),poros=(-.05,.90,.42)),perisai=qp)
