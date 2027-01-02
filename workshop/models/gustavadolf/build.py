# Raja Gustav II Adolf di Lutzen, 6/16 November 1632: kyller kulit rusa besar (Livrustkammaren LRK 31123), kerah renda, bot bermanset, rapier
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/europe/pike_shot.py').read(),'europe/pike_shot.py','exec'))
Z=Zirah('gustavadolf'); K=Z.K
Z.bahan('besi','besi_tempa','linen_putih','sol','tali_kulit','kulit_sarung','gagang',kaus='linen #e2dac6',celana_g='wol_halus #6b5f52',galon='pita #a98c4e',kyller='kulit #ab8d5e',kyller_tepi='kulit #8f7347',benang='pita #a63a2c',kancing='emas #b89a5a',bot='kulit #8a6238',bot_dalam='kulit #a97f4e',renda='polos #efe9da',sarung='kulit #b48a55',laken='wol_halus #4a443e',pita_topi='pita #a98c4e',bulu='polos #e9e2d2',pirang='polos #9a7c50',sabuk_p='kulit #8a5a34',emas_p='emas #b99650',kemeja='linen #e6dec9')
Z.selubung_kaki('kaus','kaus',-1.06,tebal=.0050,naik=.0036)
Z.baju('kemeja','kemeja',hem=-.86,lengan=ALL-.030,lengan_prof=[(0,.004),(.2,.004),(ALL,.001)],tebal=.0040,jarak=.0036,longgar=.0045,kibar=.008,lipat=.003,leher=-.128,ikat=-.60,n=11000)
celana_kembung(Z,'celana','celana_g',y0=-.690,y1=-1.165,puff=((0,.003),(.15,.010),(.40,.022),(.68,.026),(.86,.022),(.95,.012),(1,.002)),n=14,lipat=.0034,nu=85,nv=31,kelim='galon',pita='celana_g')
Z.sepatu('bot','bot',tinggi=.390,sol='sol',longgar=.006,tebal=.0050,tepi='bot')
Z.tambah_medan(('celana__',))
manset_bot(Z,'bot','bot_dalam',-1.185,[(.030,.006),(-.010,.009),(-.040,.016),(-.059,.024),(-.062,.032),(-.045,.039),(-.010,.047),(.030,.056),(.066,.066)],condong=.006,keliman=.0024)
manset_bot(Z,'kaushose','linen_putih',-1.185,[(-.020,.006),(-.046,.0125),(-.0655,.021),(-.0685,.031),(-.058,.0415),(-.035,.0480),(-.010,.0535),(.006,.0585)],condong=.006,teb=.0014,keliman=.0010,renda='renda',lb_renda=.024,n_renda=18)
taji(Z,'taji','bot',logam='emas_p',tali='bot_dalam')
Z.baju('kyller','kyller',hem=-.935,lengan=ALL-.018,lengan_prof=[(0,.010),(.12,.011),(.27,.008),(.42,.004),(ALL,.0025)],tebal=.0074,longgar=.0030,kibar=.085,lipat=.006,nl=6,pinggang=-.555,leher=-.116,ikat=-.566,cekik=.005,kerut=.0002,belah=[('depan',-.655),('samping',-.66),('belakang',-.60)],n=20000)
Z.tudung('kerah','kyller',rb=.092,atas=-.112,miring=.42,muka=((0,.3),(.01,.01)),tebal=.0056,n=7000)
BT=np.minimum(Z.B,.2)
def keliling(y,o,n=96,r1=.34):      # garis keliling badan di atas kyller, tanpa lengan
    a=np.linspace(0,2*np.pi,n,endpoint=False); yy=y(a) if callable(y) else 0*a+y; d=np.stack([np.sin(a),0*a,np.cos(a)],1); c=np.stack([0*a,yy,0*a+Z.CZ],1); r=radius(BT,Z.lo,Z.h,c,d,r1); r=N.gaussian_filter1d(np.minimum(r,.235),1.2,mode='wrap'); return c+d*(r+o)[:,None]
K.pipa('kyller__kyller_tepi',keliling(lambda a:-.560-.030*np.clip(np.cos(a),0,1)**10,.0004),.0016,True,ns=6)      # jahitan pinggang yang runcing di depan
K.pipa('kyller__kyller_tepi',keliling(lambda a:-.568-.030*np.clip(np.cos(a),0,1)**10,.0002),.0008,True,ns=4)
Z.kancing('kyller','kancing',-.160,-.572,18,r=.0046,o=.0008)
for y in np.linspace(-.160,-.572,18): F=Z.muka_badan(1); K.pipa('kyller__benang',F(np.linspace(-.016,-.003,5),0*np.zeros(5)+y,.0006),.0009,ns=4)
F=Z.muka_badan(1); y=np.linspace(-.150,-.585,60); K.pipa('kyller__kyller_tepi',F(0*y+.0065,y,.0004),.0009,ns=4)
Z.bilah_bahu('kyller','kyller',-.030,.020,1,sudut=104,teb=.0050,naik=.0030,cembung=.006,jns_tepi='kyller_tepi')
gauntlet_=Z.sarung_tangan('sarungtangan','sarung',tebal=.0026,lengan=.03); Z.pelindung_lengan('sarungtangan','sarung',x0=.100,x1=AL2-.004,penuh=True,tali=None,teb=.0026,tepi=.0018,lebih=.0045,relief=lambda a,x:.026*np.clip((.225-x)/.13,0,1)**1.3)
LB=.95; lb=[(0,.0145),(.5,.0125),(.9,.0080),(.97,.0048),(1,.0004)]; KP=Kaku(); g=sarung_pedang(KP,LB,lb,logam='besi_tempa',gelang=(.07,.22),nm='sarungpedang',gelang_h=.008); Z.sabuk('sarungpedang','sabuk_p',y=-.604,w=.0125,logam='emas_p',ujung=.08); Z.gantung(KP,g,sisi=1,pit=(48,54,60),zz=(-.02,.01,-.05,-.08,.04),tali='sabuk_p',logam='emas_p',luar=10.)
kerah_jatuh(Z,'kerahrenda','linen_putih',lebar=lambda t:.088+.020*np.clip(np.cos(t),0,1)**2+.012*np.abs(np.sin(t)),celah=(2.,13.),renda='renda',lb_renda=.026,n=30,tali='renda',ytop=-.118)
kumis_janggut(Z,'pirang',lebar=.033,naik=.007,janggut=.034,lj=.015,n=170,nj=160)
Z.rambut('pirang',garis=((0,.074),(.55,.070),(.95,.045),(1.25,-.020),(1.50,-.010),(1.75,-.050),(2.10,-.100),(3.15,-.112)),tebal=.0055,janggut=False,n=8000,nm='rambut')
H=topi_lebar(Z,'laken','pita_topi',Yt=.166,naik=lambda t:.050*np.exp(-((np.mod(t,2*np.pi)-np.pi/2)/.55)**2))
q=H.tahap('bulutopi',60,(0,.12,0)); a0=H(W(75.),.10,.004); e=np.linspace(0,1,9); pl=np.stack([a0[0]+.012+.034*np.sin(np.pi*e*.85),a0[1]+.066*np.sin(np.pi*e*.72)-.012*e**2,a0[2]-.245*e],1); [plum(K,q,'bulu',pl+np.array([dx,dy,dz])*e[:,None],lebar=.040,n=220,r=.0015,jatuh=.024,seed=s_) for dx,dy,dz,s_ in((.0,.0,0.,4),(-.050,.022,.030,5))]
T=Kaku(); bilah_pedang(T,'rapier__baja' if False else 'rapier__besi',LB,lb,YB=.066,jenis='intan',tb=.0034); hulu_rapier(T,'rapier',.062,logam='emas_p',gagang='gagang',jenis='sapu')
Z.ikut=dict(janggut='kemeja',rambut='kemeja',kerah='kyller',kaushose='bot',taji='bot')
Z.selesai(['kemeja','kaus','celana','bot','kyller','kerahrenda','sarungpedang','sarungtangan','helm','rapier'],'helm',kanan=dict(K=T,grup='rapier',nama='rapier',r=.0125,titik=(-.36,-.60,.25),poros=(-.20,1.,.42),mata=(0,-.4,1.)))
