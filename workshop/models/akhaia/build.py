# Prajurit Akhaia barat sekitar 1150 SM dari Makam 3 Portes: penutup kepala berpita perunggu, pelindung betis berkawat, pedang Naue II
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/greek/kit.py').read(),'greek/kit.py','exec'))
Z=Zirah('akhaia'); K=Z.K
Z.bahan('besi','besi_gelap','perunggu','perunggu_terang','linen','kulit_sabuk','tali_kulit','kulit_sarung','sol','kayu_tombak','gading','tepi_sepatu','bulu_kuda','papan','tali_pegangan','rambut_kepala','emas',wol_krem='wol_halus #d8cbad',bata='pita #96432c',topi='kulit #3c281d',muka='kulit #8a5c38',lapis='linen #cbbd9c',kawat='logam #b9853f')
Z.sandal(naik=.050,silang=4)
Z.baju('tunik','wol_krem',hem=-.965,leher=-.135,lengan=.16,longgar=.004,kibar=.044,lipat=.024,ikat=-.60,tepi='bata',tepi_w=.010,tepi_di=('hem','lengan'))
Z.sabuk('sabuk','kulit_sabuk',y=-.600,w=.0250,logam=None,ujung=0)
def rl(q,x):      # rusuk tengah, dua rusuk sejajar tepi, dua lingkaran timbul
    b=np.abs(q); r=.0026*np.exp(-(q/.060)**2)+.0024*np.exp(-((b-.83+.10*x/.26)/.050)**2); cx,cy,R_=.46,.105,.036; d=np.hypot((b-cx)*.075,x-cy); return r+.0026*np.exp(-((d-R_)/.0042)**2)+.0030*np.exp(-(d/.008)**2)
def hias(K2,F,T):
    L=.26
    for x in np.arange(.016,.246,.0095): b=1-2*x/L; [K2.pipa('betis__perunggu_terang',F(np.array([sg*.155,sg*.095,sg*.155]),np.array([b-.022,b,b+.022]))+u_(T.luar(F(np.array([sg*.155,sg*.095,sg*.155]),np.array([b-.022,b,b+.022]))))*.0016,.0008,ns=4) for sg in(1,-1)]
    for sg in(1,-1):
        for k in range(4):      # kawat berombak di tepi
            e=np.linspace(0,np.pi,11); b=.80-.52*k-.0; p=F(sg*(1+0*e),b-.19*(1-np.cos(e))/1.0); o=u_(T.luar(p)); t_=u_(np.cross(o,np.gradient(p,axis=0))); d=p-F(sg*(.97+0*e),b-.19*(1-np.cos(e))); K2.pipa('betis__kawat',p+u_(d)*(.011*np.sin(e))[:,None]+o*.0012,.0014,ns=5)
Z.pelindung_kaki('betis','perunggu_terang',y0=-1.140,y1=-1.400,sudut=112,lebih=.0060,relief=rl,tepi=.0016,tali='tali_kulit',n_tali=4,hias=hias,nu=61,nv=53)
def lap(K2): T,L=Z.tungkai(-1.134,-1.406,.0036); a=np.linspace(W(-114),W(114),33); K2.lembar('betis__lapis',lambda p,x:T(p,np.asarray(x)*L),a,np.linspace(0,1,15),0.,.0020,T.luar)
Z.tiap_kaki(lap)
H=Helm(Z,AX=.1030,AF=.1190,AB=.1210,Yb=.040,Yt=.200,pang=2.1,profil=[(0,1),(.25,1.005),(.50,1.01),(.75,1.015),(.93,1.02),(.97,1.005),(.985,.96),(.992,.70),(1,.03)]); H.kubah('topi',nv=41,gulung=.0024)
q=H.tahap('dahi',20,[0,.05,.03]); Hh=.160; fy=lambda y:y/H.LP
for j in range(4):
    f0=fy(.006+.039*j); f1=fy(.006+.039*j+.028); K.lembar(f'{q}__perunggu_terang',lambda t,v,f0=f0,f1=f1:H(t,f0+(f1-f0)*np.asarray(v),.0012+.0010*np.cos(np.pi*(2*np.asarray(v)-1))**2*0),np.linspace(-np.pi,np.pi,97),np.linspace(0,1,4),0.,.0012,H.luar,tepi=True); a=np.linspace(-np.pi,np.pi,97)[:-1]; [K.pipa(f'{q}__perunggu_terang',H(a,0*a+f,.0026),.0015,True,ns=5) for f in(f0+.004,f1-.004)]; a=(np.arange(36)+.5)*2*np.pi/36; paku(K,f'{q}__perunggu_terang',H(a,0*a+(f0+f1)/2,.0024),H.n(a,0*a+(f0+f1)/2),.0026,.0016)
    if j<3: a=(np.arange(46)+.5*(j%2))*2*np.pi/46; f=fy(.006+.039*j+.0335); paku(K,f'{q}__perunggu_terang',H(a,0*a+f,.0014),H.n(a,0*a+f),.0040,.0026)
for sg in(1,-1): p=Cs(range(4),np.array([H(W(88),.03,.002),[.0905,-.055,.030],[.050,-.110,.058],[0,-.124,.066]]))(np.linspace(0,3,24))*[sg,1,1]; K.pipa(H.tahap('tali',45,[0,-.03,.05])+'__tali_kulit',p,.0018,ns=5)
LB=.515; lb=[(0,.0230),(.06,.0185),(.5,.0175),(.85,.0155),(1,.0010)]; KP=Kaku(); g=sarung_pedang(KP,LB,lb,kulit='kulit_sarung',logam='perunggu',gelang=(.03,.14,.25,.36,.45),nm='pedang',gelang_h=.008,ujung=.030); gagang_pedang(KP,'pedang__gading',GP=.046,lilit=0); [KP.pipa('pedang__perunggu_terang',np.stack([sg*(.0140+.006*np.clip((np.abs(np.linspace(-1,1,15))-.6)/.4,0,1)**2),.048*np.linspace(-1,1,15),0*np.linspace(-1,1,15)],1),.0030,ns=6) for sg in(1,-1)]
palang_pedang(KP,'pedang__perunggu_terang',.010,L=.030,h=.0080,t=.0075,turun=.008); [KP.pipa('pedang__perunggu_terang',np.array([[0,-.046,0],[sg*.014,-.053,0],[sg*.026,-.066,0]]),np.array([.0060,.0052,.0034]),ns=7) for sg in(1,-1)]; paku(KP,'pedang__perunggu_terang',np.array([[x,y,z*.0092] for x,y in((0,-.028),(0,.0),(0,.026),(-.016,.011),(.016,.011)) for z in(1,-1)]),[[0,0,z*1.] for x in range(5) for z in(1,-1)],.0032,.0016); Z.telamon(KP,g,w=.0120)
KB=Kaku(); g=sarung_pedang(KB,.13,[(0,.0125),(.5,.0115),(.9,.0070),(1,.0008)],kulit='kulit_sarung',logam='perunggu',gelang=(.03,),nm='belati',gelang_h=.006,ujung=.016); gagang_pedang(KB,'belati__kayu_tombak',GP=.040,lilit=0); palang_pedang(KB,'belati__perunggu_terang',.004,L=.016,h=.0040,t=.0070); bonggol(KB,'belati__perunggu_terang',-.040,'kacang',r=.011,t=.008); Z.gantung(KB,g,sisi=-1,tali='tali_kulit',tali_w=.0045)
T=Kaku(); tombak_lengkap(T,-1.10,1.00,.22,.0120,'tombak',besi='perunggu_terang',kayu='kayu_tombak')
S=Kaku(); SP=lonjong(.55,.55,bulge=.030,tegak=.030); dl,bl,HZ=perisai_bentuk(S,SP,tepi='kulit_sabuk',rt=.0070,TK=.009,umbo='perunggu_terang',umbo_r=.060,umbo_h=.045)
e=np.linspace(0,2*np.pi,73)[:-1]; [S.pipa('perisai__kulit_sabuk',np.stack([q*np.sin(e),q*np.cos(e),0*e-.030*(q/.275)**2+.0012],1),.0013,True,ns=5) for q in(.245,.170,.110)]
Z.selesai(['sepatu','tunik','sabuk','betis','helm','pedang','belati','tombak','perisai'],'helm',kanan=dict(K=T,grup='tombak',nama='tombak',r=.0120,titik=(-.40,-.52,.225),lantai=-1.10),perisai=dict(K=S,dalam=dl,belakang=bl,HZ=HZ,r=.0098))
