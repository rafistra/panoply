# Retiarius sekitar tahun 200: jaring, trisula, pelindung bahu perunggu bergambar laut (MANN 5639), menurut mosaik Nennig
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/roman/kit.py').read(),'roman/kit.py','exec'))
Z=Zirah('retiarius'); K=Z.K
Z.bahan('besi','besi_tempa','besi_gelap','besi_terang','perunggu','perunggu_terang','linen','linen_cawat','kulit_sabuk','tali_kulit','kulit_sarung','sol','kayu_tombak','kayu_gagang','kayu','kayu_perisai','tali_pegangan','tepi_perisai','kulit','tepi_sepatu','kuningan','tulang_gagang','gelap','rambut_kepala','jala_rami',kain_cawat='linen #4d5d6e',kain_biru='linen #a9b2b8',kain_bantal='linen #d6c9a8',sabuk_kuning='kulit #c9a866',tali_gelap='kulit #5a3c26',pita_biru='pita #8fb0c8')
Z.cawat('cawat','kain_cawat',sabuk='sabuk_kuning',logam=None,y=-.590,turun=-.960,w=.050,sisi=.20); [K.pipa('cawat__tali_gelap',Z.Sb(np.linspace(0,2*np.pi,121)[:-1],v,.0036),.0013,True,ns=5) for v in(-.6,.6)]
Z.rambut(janggut=False,nm='rambut',tebal=.0090)
T_,L=Z.tungkai(-1.165,-1.215,.0006); K2=Kaku(); a=np.linspace(0,2*np.pi,49); lu=lambda Q:(Q-np.array([J['knee'][0],0,J['knee'][2]]))*[1,0,1]; K2.lembar('lilit__pita_biru',lambda a,x:T_(a,x*.021+.004,.0020),a,np.linspace(0,1,4),0.,.0016,lu); p=T_(np.array([.7]),np.array([.015]))[0]; [K2.pipa('lilit__pita_biru',np.array([p,p+[.004,-.016,.006],p+[-.004+k*.012,-.050,.006]]),np.array([.0030,.0026,.0022]),ns=5) for k in(0,1)]
for n_,m in K2.hasil().items(): K.tambah(n_,m); K.tambah(n_,cermin([m])[0])
Z.sepatu('lilit','kain_bantal',tinggi=.150,tepi='kain_bantal'); z0,Lk=_ujung_kaki(Z)
q='lilit__kain_bantal'; m=Z.J[q]; V,N_,B,U,Fc=_iris_medan(np.asarray(m[0],float),np.asarray(m[1],float),(np.asarray(Z.W[q],float) if isinstance(Z.W.get(q),np.ndarray) else np.zeros((len(m[0]),2))),np.asarray(m[3],float) if len(m)>3 else np.zeros((len(m[0]),2)),np.asarray(m[2]).reshape(-1,3),lambda P:np.maximum(z0+Lk*.62-P[:,2],-9*(P[:,1]>-9))); V,N_,B,U,Fc=_iris_medan(V,N_,B,U,Fc,lambda P:np.where(P[:,2]>z0+Lk*.05,P[:,1]-(yF+.010),P[:,1]-(yF+.004))); Z.J[q]=(V,u_(N_),Fc,U); isinstance(Z.W.get(q),np.ndarray) and Z.W.__setitem__(q,B); Z.W.pop('_kaki',None)
Z.manica_kain('lengan','kain_biru',n=10,tebal=.0085,sisi=1,tali='tali_gelap',tangan=False)
KV=Kanvas(.24,.24,px=2600)      # gambar laut di pelindung bahu: kepiting, kemudi, jangkar, lumba-lumba melilit trisula
KV.bulat((0,.064),.022,180,.016); [KV.garis([(s*.016,.070),(s*.034,.080),(s*.030,.098),(s*.020,.100)],[.006,.007,.008,.003],170) for s in(1,-1)]; [KV.garis([(s*.018,.060-.006*i),(s*.036,.060-.011*i),(s*.040,.048-.012*i)],.0032,150) for s in(1,-1) for i in range(3)]
KV.garis([(-.066,.072),(-.066,-.060)],.0052,160); KV.poli([(-.078,-.060),(-.052,-.060),(-.050,-.005),(-.066,.012),(-.080,-.010)],150); KV.garis([(.066,.070),(.066,-.050)],.0058,165); KV.garis([(.050,.058),(.082,.058)],.0060,165); x=np.linspace(-1,1,11); KV.garis(np.stack([.066+.026*x,-.050+.024*x**2],1),[.002]+[.0075]*9+[.002],170); KV.bulat((.066,.078),.0075,170); KV.bulat((.066,.078),.0035,40)
KV.garis([(0,.030),(0,-.090)],.0050,175); [KV.garis([(s*.011,.030),(s*.011,.016),(0,.008)],.0042,175) for s in(1,-1)]; e=np.linspace(0,1,17); KV.garis(np.stack([.016*np.sin(e*7.5),.000-.075*e],1),.004+.010*np.sin(np.pi*e)**.8,195)
hk=KV.tinggi(); G=lambda p,q:.0055*hk(np.asarray(p)*.115,(np.asarray(q)-.5)*.24)
Z.galerus('bahu','perunggu_terang',tinggi=.135,lebar=.12,turun=.120,mekar=.060,relief=G,sisi=1)
D=Kaku(); g=pugio(D,rangka=False,sarung='kulit_sarung'); Z.pasang_pugio(D,t=40)
T=Kaku(); b=trisula(T,L=1.80,gigi=.18,lebar=.075)
Q=Kaku(); jala_gladiator(Q)
Z.ikut=dict(rambut='cawat')
Z.selesai(['cawat','lilit','lengan','bahu','belati','jala','tombak'],'belati',kanan=dict(K=Q,grup='jala',nama='jala',r=.0230,titik=(-.36,-.62,.20)),kiri=dict(K=T,grup='tombak',nama='trisula',r=.0135,titik=(.42,-.56,.20),lantai=b))
