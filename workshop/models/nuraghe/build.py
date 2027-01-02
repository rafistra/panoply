# Prajurit Nuraghe sekitar abad ke-9 sampai ke-8 SM menurut patung perunggu Senorbi ("miles cornutus", Cagliari): helm bertanduk sangat panjang, zirah berbilah tegak, perisai bundar berbonggol runcing, pedang tusuk panjang
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/greek/kit.py').read(),'greek/kit.py','exec'))
exec(compile(open('/home/claude/zirah/bengkel/europe/bronze.py').read(),'europe/bronze.py','exec'))
Z=Zirah('nuraghe'); K=Z.K
Z.bahan('perunggu','perunggu_terang','linen','kulit_sabuk','tali_kulit','papan','tali_pegangan','tepi_perisai','gagang',wol_tunik='wol #c9b48a',tepi_wol='pita #8a3a2a',kulit_zirah='kulit #6b3f24',kulit_betis='kulit #7a4c2b',muka='kulit #8a5a34',rumbai='wol #a8432f')
Z.baju('tunik','wol_tunik',hem=-.905,leher=-.128,lengan=.10,longgar=.003,lengan_prof=[(0,.004),(.10,.009)],kibar=.030,lipat=.014,tepi='tepi_wol',tepi_w=.012,tepi_di=('hem','lengan'),ikat=-.60)
# pelindung tulang kering: tepi tebal, ujung atas meruncing menutup lutut, diikat di belakang
rb=lambda a,x:.0030*np.clip((np.abs(a)-.62)/.16,0,1)*np.clip((1.-np.abs(a))/.10,0,1)+.0028*g_(a,.07)
Z.pelindung_kaki('betis','kulit_betis',y0=-1.112,y1=-1.535,sudut=112,lebih=.0095,teb=.0030,relief=rb,tepi=.0034,jns_tepi='kulit_sabuk',tali='tali_kulit',lutut=.040,n_tali=3)
# zirah: bilah perunggu tegak di atas kulit keras, pelat bahu utuh, punggung pendek
A_=Cangkang.ATAS; h6=lambda g:halus_garis(g,6)
gd=h6([(0,-.262),(.172,-.262),(.172,-.262),(.172,-.118),(.172,-.118),(.156,-.080),(.140,-.015),(.140,.070),(.146,.160),(.152,A_),(.152,A_)]); gb=h6([(0,-.130),(.166,-.130),(.166,-.130),(.166,-.112),(.166,-.112),(.148,-.080),(.126,-.015),(.122,.070),(.132,.160),(.152,A_),(.152,A_)])
Fd,Fb=zirah_cangkang(Z,'zirah','kulit_zirah',gd,gb,leher=(.076,-.166,-.130),kembang=0.,kerah=.012,teb=.0030,rr=.0026,tepi='perunggu_terang',medan=False,ruang=.005)
nz='zirah__perunggu_terang'
def bilah(F,x,w,s0,s1,n=29,o=.0030): q=np.linspace(0,1,n); K.lembar(nz,lambda u,v:F(x+w*np.asarray(u),s0+(s1-s0)*np.asarray(v),.0016*(1-np.asarray(u)**2)),np.linspace(-1,1,5),q,o,.0011,F.luar); [paku(K,nz,F(np.array([x]),np.array([s]),o+.0024),normal_F(F,np.array([x]),np.array([s])),.0026,.0018) for s in(s0+.008,s1-.008)]
for i in range(-7,8): x=i*.0205; b=np.interp(abs(x),[0,.10,.145],[.060,.050,-.045]); bilah(Fd,x,.0078,-.246,b)
for i in range(-6,7): x=i*.0205; bilah(Fb,x,.0078,-.118,np.interp(abs(x),[0,.07,.125],[.100,.090,-.010]))
for F in(Fd,Fb):      # pelat bahu utuh di kedua sisi
    for s in(1,-1):
        xa=.082 if F is Fd else .084; f=lambda u,v,F=F,s=s:F(s*(xa+(.142-xa)*(np.asarray(u)+1)/2*(1 if F is Fd else .80)),(.070 if F is Fd else .112)+(A_-.006-(.070 if F is Fd else .112))*np.asarray(v)); K.lembar(nz,f,np.linspace(-1,1,13),np.linspace(0,1,21),.0032,.0012,F.luar)
        e=np.linspace(-1,1,13); v=np.linspace(0,1,21); K.pipa(nz,np.concatenate([f(0*v-1,v)[::-1],f(e[1:-1],0*e[1:-1]),f(0*v+1,v)])+normal_F(F,np.array([s*.11]),np.array([.15]))*.0040,.0016,ns=6)
Z.tambah_medan(('zirah__',)); Z.gelang_lengan('zirah','perunggu_terang',-.012,.062,2,sudut=128.,teb=.0014,naik=.0036,kembang=.006,rmaks=.095)
# celemek berhias di bawah zirah, dengan rumbai
Fc=Z.keliling_badan(-.80,-.55,.0015); wc=lambda v:.62+.10*v
def Cl(u,v,o=0.): u,v,o=np.broadcast_arrays(np.asarray(u,float),np.asarray(v,float),np.asarray(o,float)); return Fc(u*wc(v)*1.05,-.585-.185*v,o)
K.lembar('celemek__kulit_zirah',Cl,np.linspace(-1,1,33),np.linspace(0,1,17),.0010,.0026,lambda Q:Q*[1,0,1]-[0,0,Z.CZ])
for v in(.22,.45,.68,.94): e=np.linspace(-.98,.98,45); K.pipa('celemek__tepi_wol',Cl(e,0*e+v,.0056),.0016,ns=5)
for v0 in(.335,.565,.81): e=np.linspace(-.96,.96,37); K.pipa('celemek__rumbai',Cl(e,v0+.075*np.where(np.arange(37)%2,1,-1),.0054),.0016,ns=5)
r0=np.random.default_rng(3)
for u in np.linspace(-.985,.985,58): p=Cl(np.array([u]),np.array([.985]),.0024)[0]; d=u_(p*[1,0,1]-[0,0,Z.CZ]); q=np.linspace(0,1,5); K.pipa('celemek__rumbai',p+np.outer(q,[0,-.046,0])+np.outer(q**1.3,d)*.006+np.outer(q,[r0.normal(0,.002),0,0]),.0021*np.linspace(1,.7,5),ns=4)
Z.tambah_medan(('celemek__',))
Z.sabuk('sabuk','kulit_sabuk',y=-.580,w=.0240,ujung=0)
for v in(-.72,0,.72): a=np.linspace(0,2*np.pi,121)[:-1]; K.pipa('sabuk__perunggu',Z.Sb(a,0*a+v,.0042),.0026,True,ns=7)
Z.cakram_sabuk('sabuk','perunggu_terang',r=.030,bonggol_=.010,cincin_=1,o=.0075)
gelang_lengan_(Z,'gelang','perunggu_terang',AL2-.072,n=5,r=.0030,jarak=.0078,sisi=(1,-1))
# helm: topi rendah bersirip dengan pita dahi, dua tanduk panjang yang naik hampir sejajar
H=Helm(Z,AX=.0985,AF=.1220,AB=.1240,Yb=.022,Yt=.146,pang=2.1); H.kubah('perunggu_terang',gulung=.0020)
H.pita_datar('perunggu_terang',f0=.0,f1=.24,teb=.0022,tepi='perunggu'); sirip_helm(H,'perunggu_terang',lambda e:np.interp(e,[0,.15,.42,.60,.85,1],[.006,.016,.034,.030,.014,.006]),f0=.05,teb=.0028)
q=H.tahap('tanduk',12,[0,.24,.02]); n_='__perunggu_terang'; p0=H(W(54),.40,-.004)
K.pipa(q+n_,H(0*np.linspace(0,1,9),np.linspace(.0,.30,9),.0036),.0036,ns=8)
tanduk_(K,q+n_,[p0,p0+[.022,.040,.034],[.096,.235,.150],[.098,.400,.215],[.084,.580,.222],[.060,.750,.186],[.040,.880,.132]],[(0,.0190),(.10,.0185),(.5,.0160),(.9,.0115),(1,.0105)],n=60,ns=14,cincin=((.030,.0225,.006),))
for s in(1,-1): K.bola(q+n_,np.array([.040*s,.882,.131]),.0112,(1,1,1),2)
# pedang tusuk panjang, digenggam tegak di tangan kanan
LB=.86; lb=[(0,.0170),(.05,.0150),(.5,.0130),(.94,.0090),(1,.0012)]
T=Kaku(); bilah_pedang(T,'stocco__perunggu_terang',LB,lb,YB=.060,jenis='intan',tb=.0090); gagang_pedang(T,'stocco__gagang',GP=.050,lilit=0); palang_pedang(T,'stocco__perunggu_terang',.056,L=.036,h=.0070,t=.0100); bonggol(T,'stocco__perunggu_terang',-.050,'bola',r=.0150)
for y,w in((.16,.0165),(.40,.0155),(.64,.0140)): balok(T,'stocco__perunggu',np.array([y-.005,y-.003,y+.003,y+.005]),np.array([w-.002,w,w,w-.002]),np.array([.0075,.0092,.0092,.0075]),2.4,nn=14)
# perisai bundar: kulit di atas papan, alur memancar, bonggol runcing; tiga belati terselip di belakangnya
S=Kaku(); R=.290
def pola(a,r):
    a=np.asarray(a,float)%(2*np.pi); k=np.abs((a/(np.pi/2))%1-.5)*2; x=r*np.sin(a); y=r*np.cos(a); sek=np.floor(a/(np.pi/2)).astype(int)%2; g=np.where(sek==0,np.sin(r*58),np.sin((x-y*np.where(x*y>0,1,-1))*44)); g=np.clip(g*1.6,-1,1)*.5+.5; return .0022*g*np.clip((r-.36)/.03,0,1)*np.clip((.90-r)/.03,0,1)*np.clip((.97-k)/.05,0,1)
dl,bl=perisai_lingkar(S,R,.020,TK=.009,rt=.0062,relief=pola,tepi='perunggu',paku_pegang=False,pegang=('tengah',-.074)); zf=lambda r:-.020*(r/R)**2
cakram_z(S,'perisai__perunggu_terang',R,[(.0004,.088),(.006,.082),(.018,.056),(.034,.034),(.058,.020),(.086,.012),(.100,.0016),(.1005,-.004)])
e=np.linspace(0,2*np.pi,73)[:-1]; S.pipa('perisai__perunggu_terang',np.stack([.262*np.sin(e),.262*np.cos(e),0*e+zf(.262)+.001],1),.0030,True,ns=6)
for i in range(4): a=i*np.pi/2+np.pi/4*0; q=np.linspace(.10,.262,9); S.pipa('perisai__perunggu_terang',np.stack([q*np.sin(a),q*np.cos(a),zf(q)+.0012],1),.0032,ns=6)
for x in(-.075,0.,.075):
    zb=-.0330; d=np.array([x*.18,1.,0]); d=u_(d); B=lambda t,z=zb:np.array([x,0,z])+np.outer(np.atleast_1d(t),d); K2=Kaku(); balok(K2,'perisai__perunggu_terang',np.r_[np.linspace(-.335,-.30,6),np.linspace(-.28,.27,12)],np.r_[np.linspace(.0008,.010,6),np.linspace(.0115,.0150,12)],np.full(18,.0024),2.,nn=12); balok(K2,'perisai__gagang',np.array([.27,.272,.300,.345,.347]),np.array([.013,.0165,.0095,.0095,.008]),np.array([.005,.0065,.0060,.0060,.005]),2.3,nn=12)
    for s in(1,-1): K2.pipa('perisai__gagang',np.array([[0,.340,0],[s*.018,.352,0],[s*.034,.350,0],[s*.040,.338,0]]),np.array([.0070,.0066,.0056,.0030]),ns=8)
    c,sn=d[1],d[0]; M=np.array([[c,sn,0],[-sn,c,0],[0,0,1.]]); [S.tambah(n,putar(m,M,np.array([x,0,zb]))) for n,m in K2.hasil().items()]
for y in(.215,-.200): S.isi('perisai__tali_kulit',[Sj.pita(np.array([[-.150,y,zf(np.hypot(.150,y))-.0125],[-.112,y,-.0372],[.112,y,-.0372],[.150,y,zf(np.hypot(.150,y))-.0125]]),np.repeat([[0,1.,0]],4,0),.0030,.0090)])
Z.selesai(['tunik','betis','celemek','zirah','sabuk','gelang','helm','stocco','perisai'],'helm',kanan=dict(K=T,grup='stocco',nama='stocco',r=.0125,titik=(-.37,-.52,.24),poros=(.02,1.,.10),mata=(0,0,1.)),perisai=dict(K=S,dalam=dl,belakang=bl,HZ=[0,0,-.074],r=.0098))
