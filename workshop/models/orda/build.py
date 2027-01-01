# Prajurit Gerombolan Emas sekitar 1330 menurut Dmitrievskaya-1, kurgan 1 makam 2, wilayah Kuban
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/eastern/kit.py').read(),'eastern/kit.py','exec'))
Z=Zirah('orda'); K=Z.K
Z.bahan('rantai','besi','besi_gelap','besi_tempa','perak','linen','kulit_sabuk','tali_kulit','sol','tepi_sepatu','gagang','kulit','bulu_panah','kayu_panah','kayu_tombak','tali_pegangan','tepi_perisai','papan','rambut_kepala',kulit_bot='kulit #4a2f20',wol_celana='linen #a5946e',sutra_kaftan='linen #2f4266',pita_kaftan='pita #8d2f2b',emas_sepuh='perunggu #c9983f',kulit_sarung='kulit #231d1c',pita_puncak='kulit #93302a',anyam_a='pita #b58a4c',anyam_b='pita #8e2c27',anyam_c='pita #2f4f63')
Z.celana('celana','wol_celana',bawah=-1.40,prof=((-.72,.012),(-.95,.024),(-1.10,.020),(-1.22,.008),(-1.40,.002)))
Z.sepatu('bot','kulit_bot',tinggi=.290,tepi='tepi_sepatu',longgar=.002)
Z.baju('kaftan','sutra_kaftan',hem=-1.15,lengan=ALL-.012,longgar=.003,lengan_prof=[(0,.005),(.25,.007),(.42,.004),(ALL,.002)],kibar=.046,leher=-.116,lipat=.026,buka='silang',tepi='pita_kaftan',tepi_w=.012,tepi_di=('hem','lengan','buka','leher'),ikat=-.590,belah=[('belakang',-.85)])
Z.pelindung_kaki('kaki','besi',y0=-1.215,y1=-1.560,sudut=86,lebih=.0060,tali='tali_kulit',relief=lambda a,x:.0055*np.exp(-(a/.07)**2),tepi=.0018,nu=21,nv=23)
Z.pelindung_kaki('kaki','besi',y0=-1.045,y1=-1.195,sudut=80,lebih=.0080,tali='tali_kulit',n_tali=1,relief=lambda a,x:.0065*np.exp(-((x-.070)/.050)**2)*np.clip(1-np.abs(a)**2.5,0,1)+.006*np.clip((x-.12)/.03,0,1)**2,tepi=.0018,nu=21,nv=23); Z.pelindung_kaki('kaki','rantai',y0=-1.185,y1=-1.228,sudut=76,lebih=.0068,tepi=.0006,nu=21,nv=23)
Z.baju('rantai','rantai',hem=-.93,lengan=.290,tebal=.0052,longgar=.004,lengan_prof=[(0,.005),(.22,.008),(.290,.013)],kibar=.034,lipat=.010,leher=-.124,ikat=-.590,belah=[('belakang',-.80)],n=26000)
C=[Z.cakram_badan('cakram','emas_sepuh',sg*25,-.345,r=.072,cembung=.016,tepi=.010) for sg in(1,-1)]+[Z.cakram_badan('cakram','emas_sepuh',180,-.315,r=.075,cembung=.016,tepi=.010)]
for sg,(p,n) in zip((1,-1),C[:2]):
    Z.tali_badan('cakram','tali_kulit',[p+[sg*.018,.074,0],[sg*.105,-.190,.005],[sg*.085,-.205,-.085],C[2][0]+[sg*.050,.056,0]]); Z.tali_badan('cakram','tali_kulit',[p+[sg*.066,-.030,-.012],[sg*.185,-.410,-.01],[sg*.110,-.395,-.11],C[2][0]+[sg*.060,-.046,0]])
K.isi('cakram__tali_kulit',[Sj.pita(np.array([C[0][0]+[-.070,0,.004],(C[0][0]+C[1][0])/2+[0,0,.014],C[1][0]+[.070,0,.004]]),np.repeat([[0,1.,0]],3,0),.0024,.0070)])
Z.pelindung_lengan('lengan','besi',x0=-.030,sudut=98,siku=.026,tali='tali_kulit',tepi=.0016,dalam='besi',relief=lambda a,x:.0032*np.exp(-(a/.06)**2))
Z.sabuk('sabuk','kulit_sabuk',y=-.592,w=.0120,logam='perak',keping=8,ujung=.18)
Z.rambut(janggut=True)
H=Helm(Z,AX=.1010,AF=.1190,AB=.1210,Yb=.018,Yt=.196,profil=[(0,1),(.15,.995),(.30,.985),(.37,.94),(.55,.68),(.78,.33),(1,.035)])
H.kubah('besi',nv=33); H.pita_tegak('besi',4,.0070,.0040,.36,.97,teb=.0010,fase=np.pi/4,nm='sambungan',paku_='besi_tempa',jarak=.030); H.pita_datar('besi',.33,.37,teb=.0010,nm='patahan'); e=np.linspace(0,2*np.pi,21)[:-1]
H.puncak('besi',((0,.011),(.004,.008),(.008,.004),(.010,.0006))); K.pipa('kabuto_puncak__besi',np.stack([.0100*np.cos(e),H.ya+.006+.0100*np.sin(e),0*e+H.za],1),.0022,True,ns=7); q=H.tahap('pitakain',9,[0,.10,-.06]); e=np.linspace(0,1,16)
for sg in(1,-1): p=np.stack([sg*(.002+.014*e),H.ya+.004-.006*e-.185*e**1.7,H.za-.002-.135*e**.62],1); K.isi(f'{q}__pita_puncak',[Sj.pita(p,np.repeat([[1.,0,0]],16,0),.0018,.0060)])
LB=.86; lb=[(0,.0165),(.4,.0160),(.80,.0145),(.95,.0095),(1,.0005)]
KP=Kaku(); g=sarung_pedang(KP,LB,lb,RC=2.3,logam='besi_tempa',gelang=(.10,.38),nm='sabel',gelang_h=.010,ujung=.050); palang_pedang(KP,'sabel__besi_tempa',.012,L=.044,h=.0050,t=.0070,ujung=1.3); gagang_pedang(KP,'sabel__gagang',w=.0125,t=.0090,lilit=0); bonggol(KP,'sabel__besi_tempa',-.044,'kacang',r=.0130,t=.0075); Z.gantung(KP,g,sisi=1)
KW=Kaku(); g=tabung_panah(KW,L=.66,w0=.046,w1=.074); Z.gantung(KW,g,sisi=-1,pit=(44,50,56),yaw=(-6,0,6),zz=(-.03,0,.03),tali_w=.0060)
T=Kaku(); tombak_lengkap(T,-1.10,1.10,.33,.0125,'tombak',bentuk=((0,.16,.26,.40,.80,1),(.0080,.0085,.0075,.0085,.0065,.0006)),tebal=.0085,besi='besi')
S=Kaku(); R_=.325; cb=.060; dl,bl=perisai_lingkar(S,R_,cb,TK=.010,muka='anyam_a',dalam='papan',umbo=None,tepi='anyam_b',rt=.0070); zf=lambda r:-cb*(np.asarray(r)/R_)**2
for i,r in enumerate(np.arange(.078,R_-.006,.0082)): a=np.linspace(0,2*np.pi,41)[:-1]; c='anyam_b' if i%11 in(4,5) else 'anyam_c' if i%11 in(8,) else 'anyam_a'; S.pipa(f'perisai__{c}',np.stack([r*np.sin(a),r*np.cos(a),0*a+zf(r)+.0010],1),.0040,True,ns=4)
bubut(S,'perisai__besi',[.0175,.016,.012,.0060,.0026,.0004],[.0004,.014,.036,.060,.073,.074],44,R=np.array([[1.,0,0],[0,0,-1.],[0,1.,0]]))
for A_ in(W(45),W(135)): x=np.linspace(-R_+.012,R_-.012,41); S.isi('perisai__besi',[Sj.pita(np.stack([x*np.sin(A_),x*np.cos(A_),zf(np.abs(x))+np.interp(np.abs(x),[0,.03,.072,.085,1],[.0190,.0150,.0068,.0066,.0066])],1),np.repeat([[np.cos(A_),-np.sin(A_),0]],41,0),.0018,.0080)])
paku(S,'perisai__besi_tempa',[[0,0,.0205]],[[0,0,1.]],.0075,.0050)
Z.ikut=dict(janggut='helm')
Z.selesai(['celana','bot','kaftan','kaki','rantai','cakram','lengan','sabuk','helm','sabel','panah','tombak','perisai'],'helm',kanan=dict(K=T,grup='tombak',nama='tombak',r=.0125,titik=(-.41,-.52,.215),lantai=-1.112),perisai=dict(K=S,dalam=dl,belakang=bl,HZ=[0,0,-.046],r=.0098))
