# Skanderbeg sekitar 1460 menurut helm Wina A 127 dan pedang A 550; pakaian rekaan
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/eastern/kit.py').read(),'eastern/kit.py','exec'))
Z=Zirah('skanderbeg'); K=Z.K
Z.bahan('rantai','baja','besi','besi_tempa','perak','linen','kulit_sabuk','tali_kulit','sol','gagang','kulit','tepi_sepatu','rambut_kepala',kulit_bot='kulit #4a2f20',hose='wol_halus #6e2224',berlapis='kapitan #c9b88f',wol_jubah='wol #8a2426',lapis_jubah='linen #c9b88f',emas_helm='emas #c99a45',tembaga_emas='emas #b98a3c',kulit_sarung='kulit #3a342c',kulit_helm='kulit #54371f',gelap='polos #1d1713',cat_merah='polos #8c2b28')
Z.celana('celana','hose',bawah=-1.40,prof=((-.72,.004),(-.95,.005),(-1.10,.004),(-1.20,.002),(-1.40,.0012)),lipat=.0016)
Z.sepatu('bot','kulit_bot',tinggi=.330,tepi='tepi_sepatu',longgar=.002)
Z.baju('berlapis','berlapis',hem=-1.07,lengan=ALL-.014,tebal=.0090,longgar=.003,lengan_prof=[(0,.003),(.25,.005),(.42,.003),(ALL,.0015)],kibar=.036,lipat=.010,leher=-.112,ikat=-.590,belah=[('depan',-.82),('belakang',-.82)])
Z.baju('rantai','rantai',hem=-.945,lengan=.290,tebal=.0052,longgar=.003,lengan_prof=[(0,.005),(.22,.007),(.29,.012)],kibar=.032,lipat=.010,leher=-.122,ikat=-.590,belah=[('depan',-.78),('belakang',-.78)],n=26000)
Z.sabuk('sabuk','kulit_sabuk',y=-.592,w=.0130,logam='besi_tempa',ujung=.18)
Z.jubah('jubah','wol_jubah',y1=-1.33,bros=None,tepi='lapis_jubah',tepi_w=.012,lipat=.016,kembang=.04)
p=Z.cakram_badan('jubah','emas_helm',0,-.176,r=.019,cembung=.007,tepi=.004)
Z.rambut(janggut=True)
H=Helm(Z,AX=.1010,AF=.1190,AB=.1240,Yb=.018,Yt=.158,profil=[(0,1),(.20,.985),(.42,.90),(.62,.755),(.80,.55),(.93,.31),(1,.05)]); E='emas_helm'
H.kubah('baja',gulung=0); H.pita_datar('kulit_helm',-.02,.115,teb=.0018,nm='tepi'); a=np.arange(18)*2*np.pi/18; q=H.tahap('tepi',20,[0,.05,.03]); [K.bola(f'{q}__{E}',H(x,.050,.0030),.0066,(1,1,1),2) for x in a]
H.pita_datar('tembaga_emas',.235,.455,teb=.0012,nm='pita',urut=17,gigi=90,gigi_h=.012,tepi=E); q=H.tahap('pita',17,[0,.08,.06]); e=np.linspace(0,2*np.pi,25)[:-1]; fm=.345; SK=H.LP
Rm_=lambda t,f:float(H.Re(t)*H.r_(f)); W2=lambda t0,x,y,o:H(t0+np.asarray(x)/Rm_(t0,fm),fm+np.asarray(y)/SK,o)
for i in range(6):
    t0=i*np.pi/3; K.pipa(f'{q}__{E}',W2(t0,.0140*np.cos(e),.0125*np.sin(e),.0030),.0012,True,ns=5); K.bola(f'{q}__perak',H(t0,fm,.0042),.0036,(1,1,1),2)
    for k in range(8): b_=k*np.pi/4; c=W2(t0,.0075*np.cos(b_),.0070*np.sin(b_),.0030); K.bola(f'{q}__{E}',c,.0036,(1,1,1),1)
HR=dict(I=[[(0,0),(0,1)]],N=[[(-.4,0),(-.4,1)],[(-.4,.8),(.1,1),(.4,.75),(.4,0)]],P=[[(-.4,-.25),(-.4,1)],[(-.4,1),(.35,.9),(.35,.2),(-.4,.05)]],E=[[(.4,1),(-.1,1),(-.4,.7),(-.4,.3),(-.1,0),(.4,0)],[(-.4,.5),(.3,.5)]],R=[[(-.35,0),(-.35,1)],[(-.35,.75),(.1,1),(.4,.85)]],A=[[(-.4,0),(-.1,1),(.35,.95),(.35,0)],[(-.3,.45),(.35,.45)]],T=[[(0,0),(0,1)],[(-.45,1),(.45,1)]],O=[[(0,0),(-.4,.25),(-.4,.75),(0,1),(.4,.75),(.4,.25),(0,0)]],B=[[(-.4,0),(-.4,1)],[(-.4,.55),(.3,.5),(.35,.1),(-.4,0)]])
for i,kt in enumerate(('IN','PE','RA','TO','RE','BT')):
    for j,h_ in enumerate(kt): [K.pipa(f'{q}__{E}',W2(i*np.pi/3+np.pi/6,np.array([x for x,_ in g_])*.0072+(j-.5)*.0200,(np.array([y for _,y in g_])-.5)*.0165,.0026),.0012,ns=5) for g_ in HR[h_]]
q=H.tahap('kambing',6,[0,.16,0]); H.ya=float(H(0.,.999)[1]); H.za=float(H(0.,.999)[2]); ya=H.ya; zc=H.za-.006; e=np.linspace(0,2*np.pi,49)[:-1]
for r_,rr in((.050,.0022),(.044,.0014)): t,f=H.di(r_*np.cos(e)*.80,H.CZ+r_*np.sin(e)*1.05); K.pipa(f'{q}__{E}',H(t,f,.0026),rr,True,ns=6)
for k in range(16): a_=k*np.pi/8; t,f=H.di(.046*.80*np.cos(a_),H.CZ+.046*1.05*np.sin(a_)); K.bola(f'{q}__{E}',H(t,f,.0030),.0050,(1,.6,1),1)
us=np.linspace(0,1,9); vs=np.linspace(0,2*np.pi,25)[:-1]
lr=Cs([0,.3,.6,.85,1],[[0,ya-.012,zc-.004],[0,ya+.024,zc-.006],[0,ya+.060,zc+.002],[0,ya+.088,zc+.016],[0,ya+.100,zc+.030]])(np.linspace(0,1,14)); K.pipa(f'{q}__{E}',lr,np.interp(np.linspace(0,1,14),[0,.15,.5,.85,1],[.040,.033,.0255,.0245,.0200]),ns=18)
kp=Cs([0,.25,.55,.8,1],[[0,ya+.112,zc+.006],[0,ya+.108,zc+.030],[0,ya+.088,zc+.062],[0,ya+.068,zc+.086],[0,ya+.060,zc+.095]])(np.linspace(0,1,18)); K.pipa(f'{q}__{E}',kp,np.interp(np.linspace(0,1,18),[0,.08,.25,.45,.65,.85,.95,1],[.004,.018,.0255,.0235,.0175,.0150,.0110,.002]),ns=18)
K.pipa(f'{q}__gelap',np.array([[-.0135,ya+.060,zc+.0790],[0,ya+.0555,zc+.0905],[.0135,ya+.060,zc+.0790]]),.0011,ns=5)
for sg in(1,-1):
    K.bola(f'{q}__gelap',[sg*.0195,ya+.1055,zc+.0410],.0062,(.6,.85,1.1),2); K.pipa(f'{q}__{E}',np.array([[sg*.0215,ya+.1055+.0068*np.sin(x),zc+.0410+.0088*np.cos(x)] for x in e[::4]]),.0014,True,ns=5); K.bola(f'{q}__gelap',[sg*.0070,ya+.0705,zc+.0925],.0024,(1,.8,1),1)
    tt=np.linspace(0,1,26); hn=Cs([0,.18,.40,.65,.85,1],[[sg*.011,ya+.128,zc+.012],[sg*.017,ya+.158,zc-.006],[sg*.027,ya+.170,zc-.048],[sg*.038,ya+.150,zc-.100],[sg*.045,ya+.112,zc-.136],[sg*.047,ya+.082,zc-.150]])(tt); K.pipa(f'{q}__{E}',hn,np.interp(tt,[0,.5,1],[.0098,.0070,.0010])*(1+.07*np.cos(tt*95)),ns=10); K.pipa(f'{q}__{E}',hn[0]+.0108*np.stack([np.cos(e[::3]),0*e[::3],np.sin(e[::3])],1),.0018,True,ns=5)
    er=np.linspace(0,1,9); ep=np.stack([sg*(.020+.052*er),ya+.116+.004*np.sin(er*3),zc+.012-.014*er],1); wd_=.0115*np.sin(np.pi*np.clip(er*.86+.14,0,1))**.8+.0005; K.isi(f'{q}__{E}',[Sj.pita(ep,np.repeat([[0,.35,1.]],9,0),.0030,wd_)])
rg=np.random.default_rng(4)
for i in range(22): a_,b_=rg.uniform(-1,1),rg.uniform(0,1); c=np.array([a_*.014,ya+.134-.010*b_,zc+.016+.022*b_]); K.pipa(f'{q}__{E}',c+.0042*np.stack([np.cos(e[::6]),np.sin(e[::6]),0*e[::6]],1),.0015,True,ns=5)
H.tali_dagu('kulit_helm')
LB=.72; lb=[(0,.0285),(.5,.0272),(.85,.0255),(.94,.0215),(.985,.0110),(1,.0010)]
KP=Kaku(); g=sarung_pedang(KP,LB,lb,logam='besi_tempa',gelang=(.05,.20),nm='sarung'); Z.gantung(KP,g,sisi=1)
T=Kaku(); pedang_tangan(T,'pedang',LB,lb,logam='baja',hias='besi',palang=.075,GP=.050,bong='bola',br=.019); bubut(T,'pedang__emas_helm',[.0030,.0040,.0048],[.0125,.0120,.0006],24,R=np.array([[1.,0,0],[0,0,1.],[0,1.,0]]).T,T=np.array([0,.125,0])); [T.pipa('pedang__emas_helm',np.stack([.010*np.sin(np.linspace(0,7,24)+k),np.linspace(.065,.108,24) if h_ else np.linspace(.142,.185,24),0*np.linspace(0,1,24)+.0034],1),.0008,ns=4) for k in(0,np.pi) for h_ in(0,1)]
Z.ikut=dict(janggut='helm')
Z.selesai(['celana','bot','berlapis','rantai','sabuk','jubah','helm','sarung','pedang'],'helm',kanan=dict(K=T,grup='pedang',nama='pedang',r=.0135,titik=(-.36,-.60,.25),poros=(-.20,1.,.42),mata=(0,-.4,1.)))
