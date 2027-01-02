# Prajurit Pikt sekitar 750-800 menurut barisan pejalan kaki di batu ukir Aberlemno 2: tunik selutut, rambut panjang, perisai bundar berbos runcing, tombak, pedang
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/europe/iron.py').read(),'europe/iron.py','exec'))
Z=Zirah('pikt'); K=Z.K
Z.bahan('besi','besi_gelap','baja','perunggu','perak','kulit_sabuk','tali_kulit','kulit_sarung','sol','tepi_sepatu','gagang','tali_pegangan','papan','kayu_tombak','tepi_perisai',sepatu_kulit='kulit #5f4029',linen_dalam='linen #d9ceb4',wol_tunik='wol_halus #6e4430',pita_tunik='pita #c8a75a',wol_celana='wol #7c7362',jubah_wol='wol #47544a',pita_jubah='pita #a8884a',rambut_kepala='rambut #7a4a26',muka='kulit #8d3a28',cat_kuning='polos #c39a4a')
Z.celana('celana','wol_celana',bawah=-1.52,prof=((-.72,.006),(-.95,.006),(-1.10,.004),(-1.24,.003),(-1.52,.002)))
Z.sepatu('sepatu','sepatu_kulit',tinggi=.075,tepi='tepi_sepatu')
Z.baju('kemeja','linen_dalam',hem=-1.095,lengan=ALL+.003,longgar=.002,lengan_prof=[(0,.002),(.3,.003),(ALL,.0004)],tebal=.0042,kibar=.030,lipat=.018,leher=-.108,ikat=-.600)
Z.baju('tunik','wol_tunik',hem=-1.060,lengan=ALL-.050,longgar=.003,lengan_prof=[(0,.003),(.3,.004),(ALL,.002)],kibar=.052,lipat=.026,leher=-.114,tepi='pita_tunik',tepi_w=.020,tepi_di=('hem','lengan','leher'),ikat=-.600)
Z.sabuk('sabuk','kulit_sabuk',y=-.600,w=.0150,logam='perunggu',ujung=.15)
LB=.70; lb=[(0,.0260),(.5,.0240),(.85,.0190),(.96,.0100),(1,.0004)]
KP=Kaku(); g=sarung_pedang(KP,LB,lb,logam='perunggu',gelang=(.05,.19),nm='pedang',gelang_h=.008,ujung=.060); palang_pedang(KP,'pedang__besi_gelap',.012,L=.044,h=.0065,t=.0095); gagang_pedang(KP,'pedang__gagang'); palang_pedang(KP,'pedang__besi_gelap',-.050,L=.032,h=.0055,t=.0095); bonggol(KP,'pedang__besi_gelap',-.055,'cuping',r=.019,t=.010); Z.gantung(KP,g,sisi=1)
def hem(t): return np.interp(np.asarray(t,float),[-60,-45,-20,10,45,75,98,114,136,150,200,255,268,280,294],[-.205,-.290,-.370,-.415,-.418,-.378,-.350,-.370,-1.08,-1.16,-1.19,-1.16,-1.06,-.82,-.45])
FS=jubah_bahu(Z,'jubah','jubah_wol',hem,t0=-60.,t1=294.,y0=-.158,tepi='pita_jubah',tepi_w=.016,naik=lambda t:np.interp(t,[-62,-20,30,65,95,130,180,230,262,280,292],[0,0,.006,.022,.027,.024,.018,.024,.026,.014,0]),siku=(.110,.070),halangan=('pedang__',))
pj=FS(.006,.34)*.60+FS(.994,.06)*.40; nj=u_(np.array([-.55,.45,.72])); bros_cincin(K,'jubah__perak',pj+nj*.0095,nj,r=.025,teb=.0034,jarum=.095,ujung='perunggu')
Z.rambut(janggut=True,nm='rambut',tebal=.0085); rambut_bahu(Z,y1=-.178)
T=Kaku(); tombak_lengkap(T,-1.10,.92,.27,.0120,'tombak',bentuk=((0,.16,.28,.44,.80,1),(.0085,.0090,.0190,.0240,.0130,.0006)),besi='besi'); T.bola('tombak__besi',[0,-1.096,0],.0185,(1,1,1),3)
S=Kaku(); R_=.240; dl,bl=perisai_lingkar(S,R_,.022,TK=.008,umbo=None,dalam='papan',rt=.0060); bos_runcing(S,'perisai__besi',z0=-.0006,R=.090,h=.098,bibir=.024,paku_='perunggu')
e=np.linspace(0,2*np.pi,97)[:-1]; [S.pipa('perisai__cat_kuning',np.stack([q*np.sin(e),q*np.cos(e),0*e-.022*(q/R_)**2+.0004],1),.0016,True,ns=5) for q in(.100,.205)]
Z.selesai(['celana','sepatu','kemeja','tunik','sabuk','rambut','pedang','jubah','tombak','perisai'],'jubah',kanan=dict(K=T,grup='tombak',nama='tombak',r=.0120,titik=(-.40,-.52,.215),lantai=-1.112),perisai=dict(K=S,dalam=dl,belakang=bl,HZ=[0,0,-.046],r=.0098))
