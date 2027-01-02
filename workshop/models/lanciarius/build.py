# Lanciarius Legio II Parthica di Apamea sekitar tahun 216: lima lembing ringan, perisai lonjong bersilang, sabuk bergesper cincin, tanpa helm
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/roman/kit.py').read(),'roman/kit.py','exec'))
Z=Zirah('lanciarius'); K=Z.K
Z.bahan('besi','besi_tempa','besi_gelap','besi_terang','perunggu','perunggu_terang','linen','linen_cawat','kulit_sabuk','tali_kulit','kulit_sarung','sol','kayu_tombak','kayu_gagang','kayu','kayu_perisai','tali_pegangan','tepi_perisai','kulit','tepi_sepatu','kuningan','tulang_gagang','gelap','rambut_kepala',wol_tunik='wol_halus #e4dcc6',ungu='pita #5d2c52',wol_jubah='wol_halus #94703f',kulit_bot='kulit #4d3322',selempang_='kulit #73462a',sarung_merah='kulit #6f2f22',muka=dict(jenis='ubin',peta='shield.jpg',kasar=.6))
Z.sepatu_tali('bot','kulit_bot',tinggi=.120); V=np.asarray(Z.J['bot__kulit_bot'][0]); K2=Kaku()
k=V[:,0]>0; xm=float(V[k][:,0].mean()); zz=np.linspace(.30,.97,14); z0,Lk=_ujung_kaki(Z); pj=[]
for z in z0+Lk*zz: j=np.flatnonzero(k&(np.abs(V[:,2]-z)<.008)); j=j[np.argmax(V[j,1]-.3*np.abs(V[j,0]-xm))]; pj.append(V[j])
pj=N.gaussian_filter1d(np.array(pj),1.,axis=0,mode='nearest'); pj=pj[pj[:,1]<yF+.115]; K2.pipa('bot__tepi_sepatu',pj+[0,.0012,.0006],.0026,ns=6); Z.pasang_lentur(K2)
Z.tunika(hem=-1.100,lengan=.505,lengan_prof=[(0,.006),(.20,.010),(.38,.007),(.505,.003)],tepi='ungu',tepi_w=.030,tepi_di=('lengan',))
Z.clavi('tunik__wol_tunik','ungu',x=.088,w=.030)
Z.cingulum('sabuk','kulit_sabuk','perunggu_terang',y=-.625,w=.0200,n=0,tali=0,ring=True); ekor_sabuk(Z,'sabuk','kulit_sabuk',-9,-62,-.625,sag=.050,juntai=.300,w=.0125,logam='perunggu_terang',belah=True); ekor_sabuk(Z,'sabuk','kulit_sabuk',9,46,-.625,sag=.030,w=.0105)
KP=Kaku(); LB=.65; g=sarung_pedang(KP,LB,[(0,.0280),(.7,.0265),(1,.0235)],kulit='sarung_merah',logam='perunggu_terang',gelang=(.09,.25),ujung=.016,mulut=.022,nm='pedang',pang=3.,gelang_h=.005,cincin=False); [bubut(KP,'pedang__perunggu_terang',[-.0125,-.0120,-.0070,0,.0070,.0120,.0125],[.0003,.022,.0330,.0345,.0330,.022,.0003],32,R=np.stack([[1.,0,0],[0,0,1.],[0,-1.,0]],1),T=[0,LB+.022,0])]; e=np.linspace(-1,1,13); KP.isi('pedang__perunggu',[Sj.pita(np.stack([0*e,.170+.085*e,.0120+.0050*np.sqrt(np.clip(1-e**8,0,1))],1),np.repeat([[1.,0,0]],13,0),.0030,.0055)])
gagang_sarung(KP,'pedang__tulang_gagang',GP=0.060); palang_pedang(KP,'pedang__kayu_gagang',.014,L=.036,h=.0110,t=.0150); bonggol(KP,'pedang__kayu_gagang',-.056,'bola',r=.0225)
Z.telamon(KP,g,w=.0350,nm_tali='selempang',bahan='selempang_',pit=(70,78),yaw=(-8,0)); c,n_=titik_tali(Z,'selempang__',-.345); cakram_di(K,'selempang__perunggu_terang',c,n_,.0300)
mantel(Z,y1=-1.130,geser=-74,lebar=50,bros='perunggu_terang',jenis='busur',ruang=.018,lipat=.017)
Z.rambut(janggut=True,nm='rambut',tebal=.0042)
T=Kaku()
for i,(x,z) in enumerate([(0,0),(.0148,0),(-.0148,0),(0,.0148),(0,-.0148)]): q=Kaku(); b_=hasta(q,nm='lembing',L=1.45+.012*(i%3),bawah=-1.06,mata=.12,r=.0070,tumit='kayu_tombak',bentuk=((0,.22,.36,.56,.82,1),(.0052,.0056,.0100,.0125,.0075,.0006))); [T.tambah(n_.replace('tombak__','lembing__'),(np.asarray(m[0])+[x,0,z],)+tuple(m[1:])) for n_,m in q.hasil().items()]
c=Cat(.75,1.05,'#7c2420',px=950); ku='#d2a63f'; bt=lambda v:np.clip(1-np.abs(v)**2.,0,1)**.5; c.bingkai(.030,.058,ku,bt); c.garis([(0,-.48),(0,.48)],ku,.060); c.garis([(-.33,0),(.33,0)],ku,.060); c.simpan(AS(Z)+'shield.jpg')
S=Kaku(); SP=scutum(.75,1.05,.060,'lonjong',p=2.); qp=perisai_siap(S,SP,muka='muka',dalam='kayu_perisai'); umbo(S,SP,'perunggu_terang',r=.058,h=.055,flens=.022)
Z.ikut=dict(rambut='tunik')
Z.selesai(['bot','tunik','sabuk','selempang','pedang','jubah','lembing','perisai'],'jubah',kanan=dict(K=T,grup='lembing',nama='lima lembing',r=.0215,titik=(-.40,-.54,.215),lantai=b_),perisai=qp)
