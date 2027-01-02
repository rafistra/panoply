# Penunggang kuda Stablesiani VI tahun 320: helm perak sepuh emas dari Deurne, taji, bros, sepatu; zirah sisik perkiraan
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/roman/kit.py').read(),'roman/kit.py','exec'))
Z=Zirah('deurne'); K=Z.K
Z.bahan('besi','alas_sisik',sisik='logam_kusam #8f9396',**{}) ; Z.bahan('besi','besi_tempa','besi_gelap','besi_terang','perunggu','perunggu_terang','linen','linen_cawat','kulit_sabuk','tali_kulit','kulit_sarung','sol','kayu_tombak','kayu_gagang','kayu','kayu_perisai','tali_pegangan','tepi_perisai','kulit','tepi_sepatu','kuningan','tulang_gagang','gelap','perak','emas_sepuh',wol_celana='wol #7a6a52',wol_tunik='linen #e0d7c0',wol_jubah='wol #93432f',kulit_sepatu='kulit #5f3d27',emas_helm='emas_sepuh #d2a24a',kulit_merah='kulit #8a2f28',muka='kulit #86301f')
Z.celana('celana','wol_celana',gombrong=.0)
Z.tunika(hem=-1.120,lengan=.50,lengan_prof=[(0,.006),(.20,.010),(.38,.007),(.50,.003)])
Z.sepatu_tali('sepatu','kulit_sepatu',tinggi=.110)
V=np.asarray(Z.J['sepatu__kulit_sepatu'][0]); k=V[(V[:,0]<0)&(np.abs(V[:,1]-(yF+.058))<.012)]; zb=float(k[:,2].min()); xc=float(k[k[:,2]<zb+.02][:,0].mean()); K2=Kaku(); hw=float(np.abs(k[k[:,2]<zb+.06][:,0]-xc).max()); a=np.linspace(-1,1,17); Pq=np.stack([xc+(hw+.0035)*np.sin(a*np.pi/2),yF+.060+.006*np.abs(a),zb-.004+.060*(1-np.cos(a*np.pi/2))],1); K2.isi('sepatu__perunggu_terang',[Sj.pita(Pq,np.repeat([[0,1.,0]],17,0),.0030,.0050)]); K2.pipa('sepatu__perunggu_terang',np.array([Pq[8],Pq[8]+[0,.001,-.012],Pq[8]+[0,.002,-.026]]),np.array([.0045,.0036,.0005]),ns=10)
for e0 in(0,-1): q=Pq[e0]; f=V[(V[:,0]<0)&(V[:,1]>yF+.050)]; z=np.linspace(0,1,9); tg=np.stack([xc+(q[0]-xc)*np.cos(z*np.pi/2)**.7,q[1]+.030*z,q[2]+.050*z],1); dd,ii=Tree(f).query(tg); K2.isi('sepatu__tali_kulit',[Sj.pita(f[ii]*.5+tg*.5+u_(f[ii]-[xc,yF+.06,zb+.06])*.0030,np.repeat([[0,1.,0]],9,0),.0022,.0055)])
Z.pasang_lentur(K2,cerminkan=False)
Z.squamata('zirah','sisik',y0=-.880,w=.025,h=.035,lengan=.16)
Z.sabuk('sabuk','kulit_sabuk',y=-.600,w=.0250,logam='perunggu_terang',ujung=.14)
mantel(Z,y1=-1.34,geser=-70,lebar=60,bros=None,ruang=.022,lipat=.018)
bros_bahu(Z,'jubah__wol_jubah','jubah__perunggu_terang',sk=1.05)
b='emas_helm'; H=helm_bubungan(Z,b,pita=b,Yt=.170,pipi=PIPI_LEBAR,hidung=True,bubung=.016,pipi_p=.118,paku_='perak',w=.0145,tali='kulit_merah')
H.pita_datar(b,f0=.0,f1=.185,teb=.0016,nm='dahi',o=.0006); [H.baris_bintil(b,f,nm='dahi',jarak=.0075,r=.0014,o=.0024) for f in(.018,.168)]
for t0 in(0,180): an=H.garis_puncak(0.,.02,61); 
[H.garis_kubah('perak',a,0*a+f,.0022,tutup=True,nm='dahi') for f in(.004,) for a in[np.linspace(0,2*np.pi,121)[:-1]]]
for sg in(1,-1):
    for t in(50,128): f=np.linspace(.20,.80,26); H.pita_tegak(b,sudut=(sg*t,),w0=.0075,w1=.0055,f0=.19,f1=.86,teb=.0014,nm='kubah',paku_='perak',jarak=.030) if False else [paku(K,f'kabuto_kubah__perak',H(W(sg*t),x,.0016)[None],H.n(W(sg*t),x)[None],.0036,.0024) for x in np.linspace(.24,.82,6)]; [H.garis_kubah(b,0*f+W(sg*(t+d)),f,.0011,nm='kubah') for d in(-5,5)]
    for t in(25,89,155):      # jangkar dari garis manik di tiap bidang
        G=lambda x,y:H(W(sg*t)+np.asarray(x)/.11,.46+np.asarray(y)/H.LP,.0008); K.pipa(f'kabuto_kubah__{b}',G(0*np.linspace(0,1,9),np.linspace(-.022,.026,9)),.0012,ns=5); x=np.linspace(-1,1,11); K.pipa(f'kabuto_kubah__{b}',G(.014*x,-.022+.010*x**2),.0012,ns=5); K.pipa(f'kabuto_kubah__{b}',G(.009*x,0*x+.018),.0012,ns=5); K.bola(f'kabuto_kubah__{b}',G(0.,.029),.0026,(1,1,1),1)
huruf(K,f'kabuto_dahi__{b}',lambda x,y:H(-W(64)+np.asarray(x)/.118,.055+np.asarray(y)/H.LP,.0026),'STABLESIA VI',0.,0.,.0125,r=.0009)
KP=Kaku(); g=gladius(KP,'spatha_lebar',sarung='kulit_sarung',logam='perunggu',LB=.72,hias=False); Z.telamon(KP,g,w=.0130)
T=Kaku(); bb=hasta(T,L=2.30,mata=.25)
S=Kaku(); SP=scutum(.75,1.00,.055,'lonjong',p=2.1); qp=perisai_siap(S,SP,muka='muka',dalam='kayu_perisai'); umbo(S,SP,'besi_tempa',r=.070,h=.066,flens=.022)
Z.selesai(['celana','tunik','sepatu','zirah','sabuk','jubah','helm','pedang','tombak','perisai'],'pedang',kanan=dict(K=T,grup='tombak',nama='tombak',r=.0125,titik=(-.40,-.52,.215),lantai=bb),perisai=qp)
